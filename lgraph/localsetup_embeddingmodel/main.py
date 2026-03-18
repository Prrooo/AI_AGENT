from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_classic.chains import RetrievalQA
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path

PDF_PATH = "cp.pdf"
CHROMA_DIR = "chroma_store"

env_path=Path(__file__).resolve().parent.parent/".env"
load_dotenv(env_path)

loader = PyPDFLoader(PDF_PATH)
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
docs = splitter.split_documents(documents)

embeddings = OllamaEmbeddings(model="mxbai-embed-large")

vectorstore = Chroma.from_documents(
    docs,
    embedding=embeddings,
    persist_directory=CHROMA_DIR  )

retriever = vectorstore.as_retriever()

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    max_tokens=512,   # allow longer answers
    timeout=30
)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",
    return_source_documents=True
)

print("Type 'exit' to quit.\n")

while True:
    q = input("Ask: ")
    if q.lower() == "exit":
        break
    res = qa_chain({"query": q})

    print("\nAnswer:\n", res["result"])
    print("\nSources:\n", [doc.metadata.get("source") for doc in res["source_documents"]])
    print("\n" + "-"*50 + "\n")

