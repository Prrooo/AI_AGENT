import uuid
import requests
from neo4j import GraphDatabase
import spacy


# Configuration
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "password"
OLLAMA_URL = "http://localhost:11434"

class SimpleGraphRAG:
    def __init__(self):
        # Connect to Neo4j
        self.driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
        
        # Load spaCy for entity extraction
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except:
            import os
            os.system("python -m spacy download en_core_web_sm")
            self.nlp = spacy.load("en_core_web_sm")
        
        self._init_schema()
    
    def _init_schema(self):
        """Create database constraints"""
        with self.driver.session() as session:
            session.run("CREATE CONSTRAINT doc_id IF NOT EXISTS FOR (d:Document) REQUIRE d.id IS UNIQUE")
            session.run("CREATE CONSTRAINT chunk_id IF NOT EXISTS FOR (c:Chunk) REQUIRE c.id IS UNIQUE")
            session.run("CREATE CONSTRAINT entity_id IF NOT EXISTS FOR (e:Entity) REQUIRE e.name IS UNIQUE")
            print("Database initialized")
    
    def embed(self, text: str) -> list:
        """Generate embedding using Ollama"""
        response = requests.post(
            f"{OLLAMA_URL}/api/embeddings",
            json={"model": "nomic-embed-text", "prompt": text}
        )
        return response.json()['embedding']
    
    def extract_entities(self, text: str) -> list:
        """Extract named entities from text"""
        doc = self.nlp(text[:10000])
        entities = []
        for ent in doc.ents:
            if ent.label_ in ['PERSON', 'ORG', 'GPE', 'PRODUCT']:
                entities.append({"name": ent.text, "type": ent.label_})
        # Remove duplicates
        seen = set()
        unique = []
        for e in entities:
            key = (e['name'].lower(), e['type'])
            if key not in seen:
                seen.add(key)
                unique.append(e)
        return unique
    
    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> list:
        """Split text into overlapping chunks"""
        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
        return chunks
    
    def add_document(self, text: str, title: str = "Untitled"):
        """
        Add document to knowledge graph
        
        Creates: (Document)-[:HAS]->(Chunk)-[:MENTIONS]->(Entity)
        """
        doc_id = str(uuid.uuid4())
        chunks = self.chunk_text(text)
        
        with self.driver.session() as session:
            # Create document node
            session.run(
                "CREATE (d:Document {id: $id, title: $title})",
                {"id": doc_id, "title": title}
            )
            
            # Process each chunk
            for i, chunk_text in enumerate(chunks):
                chunk_id = str(uuid.uuid4())
                embedding = self.embed(chunk_text)
                entities = self.extract_entities(chunk_text)
                
                # Create chunk with embedding
                session.run("""
                    MATCH (d:Document {id: $doc_id})
                    CREATE (c:Chunk {
                        id: $chunk_id,
                        text: $text,
                        embedding: $embedding,
                        index: $index
                    })
                    CREATE (d)-[:HAS]->(c)
                """, {
                    "doc_id": doc_id,
                    "chunk_id": chunk_id,
                    "text": chunk_text,
                    "embedding": embedding,
                    "index": i
                })
                
                # Create entities and relationships
                for entity in entities:
                    session.run("""
                        MATCH (c:Chunk {id: $chunk_id})
                        MERGE (e:Entity {name: $name, type: $type})
                        CREATE (c)-[:MENTIONS]->(e)
                    """, {
                        "chunk_id": chunk_id,
                        "name": entity['name'],
                        "type": entity['type']
                    })
                
                # Link consecutive chunks
                if i > 0:
                    prev_id = f"{doc_id}_chunk_{i-1}"
                    session.run("""
                        MATCH (c1:Chunk {id: $prev_id}), (c2:Chunk {id: $curr_id})
                        CREATE (c1)-[:NEXT]->(c2)
                    """, {"prev_id": f"{doc_id}_chunk_{i-1}", "curr_id": chunk_id})
        
        print(f"Added document '{title}' with {len(chunks)} chunks and entities")
        return doc_id
    
    def query(self, question: str, top_k: int = 3) -> dict:
        """
        Query the knowledge graph
        
        1. Embed question
        2. Find similar chunks (vector search)
        3. Find entity-connected chunks (graph search)
        4. Combine results
        5. Generate answer with LLM
        """
        # Embed question
        question_embedding = self.embed(question)
        
        # Extract entities from question
        question_entities = self.extract_entities(question)
        entity_names = [e['name'] for e in question_entities]
        
        with self.driver.session() as session:
            # Vector search: find chunks with similar embeddings
            # Note: In production, use Neo4j GDS or vector index. Here we calculate manually.
            result = session.run("""
                MATCH (c:Chunk)
                WHERE c.embedding IS NOT NULL
                RETURN c.id as id, c.text as text, c.embedding as emb
                LIMIT 100
            """)
            
            # Calculate cosine similarity
            def cosine_sim(a, b):
                import numpy as np
                a, b = np.array(a), np.array(b)
                return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
            
            chunks_with_scores = []
            for record in result:
                sim = cosine_sim(question_embedding, record['emb'])
                chunks_with_scores.append((record['id'], record['text'], sim, 'vector'))
            
            # Graph search: find chunks mentioning same entities
            if entity_names:
                result = session.run("""
                    MATCH (e:Entity)<-[:MENTIONS]-(c:Chunk)
                    WHERE e.name IN $names
                    RETURN c.id as id, c.text as text, count(e) as score
                """, {"names": entity_names})
                
                for record in result:
                    chunks_with_scores.append((
                        record['id'], 
                        record['text'], 
                        record['score'] * 0.1,  # Weight graph scores lower
                        'graph'
                    ))
            
            # Sort by score and deduplicate
            chunks_with_scores.sort(key=lambda x: x[2], reverse=True)
            seen_ids = set()
            top_chunks = []
            for chunk_id, text, score, source in chunks_with_scores:
                if chunk_id not in seen_ids and len(top_chunks) < top_k:
                    seen_ids.add(chunk_id)
                    top_chunks.append({
                        "id": chunk_id,
                        "text": text,
                        "score": round(score, 3),
                        "source": source
                    })
        
        # Generate answer with LLM
        context = "\n\n".join([f"[{c['source']}] {c['text']}" for c in top_chunks])
        prompt = f"""Answer the question based on the context below.

Context:
{context}

Question: {question}

Answer:"""
        
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.3}
            }
        )
        
        return {
            "question": question,
            "answer": response.json()['response'],
            "sources": top_chunks
        }
    
    def close(self):
        self.driver.close()


# Example Usage
if __name__ == "__main__":
    rag = SimpleGraphRAG()
    
    # Add a sample document
    sample_text = """
    Tesla is an electric car company founded by Elon Musk. 
    The company is headquartered in Austin, Texas. 
    Tesla produces the Model S, Model 3, Model X, and Model Y vehicles.
    
    SpaceX is a rocket company also founded by Elon Musk. 
    It is headquartered in Hawthorne, California. 
    SpaceX develops the Falcon 9 and Starship rockets.
    """
    
    rag.add_document(sample_text, "Tesla and SpaceX Overview")
    
    # Query
    questions = [
        "Who founded Tesla?",
        "Where is SpaceX located?",
        "What products does Tesla make?"
    ]
    
    for q in questions:
        print(f"\n{'='*50}")
        print(f"Q: {q}")
        result = rag.query(q)
        print(f"A: {result['answer']}")
        print(f"Sources: {[s['source'] for s in result['sources']]}")
    
    rag.close()
