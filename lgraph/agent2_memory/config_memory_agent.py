from pathlib import Path
from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, START, StateGraph, add_messages
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver

env_path=Path(__file__).resolve().parent.parent/".env"
load_dotenv(env_path)

llm = ChatGroq(
    model="llama-3.1-8b-instant"
)

class AgentState(TypedDict):
    messages:Annotated[Sequence[BaseMessage],add_messages]


def process_node(state:AgentState)->AgentState:
    response=llm.invoke(state['messages'])
    return {'messages':[response]}

checkpointer=MemorySaver()

graph=StateGraph(AgentState)
graph.add_node("procees",process_node)
graph.add_edge(START,"procees")
graph.add_edge("procees",END)
app=graph.compile(checkpointer=checkpointer)

thread_id='1'

config={'configurable':{'thread_id':thread_id}}

while True:
    user_input=input("Enter: ")
    if user_input.lower() == "exit":
        break
    response=app.invoke({'messages':[HumanMessage(content=user_input)]},config=config)
    print(response['messages'][-1].content)



