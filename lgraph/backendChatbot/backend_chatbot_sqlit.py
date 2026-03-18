from pathlib import Path
import sqlite3
from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage 
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver 
from langgraph.graph import END, START, StateGraph, add_messages

env_path=Path(__file__).resolve().parent.parent/".env"
load_dotenv(env_path)

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    max_tokens=128
)

chatbot=sqlite3.connect(database='chatbot.db',check_same_thread=False)

checkpoint=SqliteSaver(conn=chatbot)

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
# print(app.invoke({'messages':[HumanMessage(content="my name is harsh")]},config={'configurable':{'thread_id':'thread2'}}))

def retrive_allThread():
    all_thread=set()
    for items in checkpoint.list(None):
        all_thread.add(items.config['configurable']['thread_id'])
    return list(all_thread) 
    



