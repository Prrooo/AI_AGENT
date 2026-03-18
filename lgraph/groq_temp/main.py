import os
from pathlib import Path
from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, START, StateGraph, add_messages
from langchain_groq import ChatGroq
from pydantic import SecretStr

env_path=Path(__file__).resolve().parent.parent/".env"

load_dotenv(env_path)

# api_key=os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7,
    timeout=30,
    max_tokens=128
)

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage],add_messages]

def process_node(state:AgentState)->AgentState:
    res=llm.invoke(state['messages'])
    return {"messages":[res]}

graph = StateGraph(AgentState)
graph.add_node("process",process_node)

graph.add_edge(START,"process")
graph.add_edge("process",END)

app=graph.compile()

user_input=input("Enter: ")

print(app.invoke({'messages':[HumanMessage(content=user_input)]}))





