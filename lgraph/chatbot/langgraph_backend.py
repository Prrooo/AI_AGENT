from pathlib import Path
from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage 
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph, add_messages

env_path=Path(__file__).resolve().parent.parent/".env"
load_dotenv(env_path)

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    max_tokens=128
)

checkpoint=MemorySaver()

class AgentState(TypedDict):
    messages:Annotated[Sequence[BaseMessage],add_messages]

def process_node(state:AgentState)->AgentState:
    response=llm.invoke(state['messages'])
    return {'messages':[response]}

graph=StateGraph(AgentState)
graph.add_node("process",process_node)
graph.add_edge(START,"process")
graph.add_edge("process",END)

app=graph.compile(checkpointer=checkpoint)
# print(app.invoke({'messages':[HumanMessage(content="hello how are you")]},config={'configurable':{'thread_id':'thread1'}}))



