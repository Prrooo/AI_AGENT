from typing import Annotated, TypedDict, Sequence
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, START, StateGraph, add_messages
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="key"
)

class AgentState(TypedDict):
    messages:Annotated[Sequence[BaseMessage],add_messages]

def process_node(state:AgentState)->AgentState:
    response=llm.invoke(state['messages'])
    return {'messages':[response]}

graph=StateGraph(AgentState)
graph.add_node("process",process_node)
graph.add_edge(START,"process")
graph.add_edge("process",END)

app=graph.compile()

user_input=input("Enter: ")

print(app.invoke( {'messages':[HumanMessage(content=user_input)]} )  )

