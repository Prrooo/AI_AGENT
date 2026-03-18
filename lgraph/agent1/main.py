from pydantic import SecretStr
from typing import List, TypedDict
from langchain_core.messages import HumanMessage
from langchain_community.chat_models.edenai import ChatEdenAI
from langgraph.graph import StateGraph, START, END

class AgentState(TypedDict):
    messages: List[HumanMessage]

llm = ChatEdenAI(
    edenai_api_key=SecretStr("key"),
    model="openai/gpt-3.5-turbo",
    provider="openai",
    temperature=0.2,
    max_tokens=250,
)

def req_node(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    print("AI:", response.content)
    return state


graph = StateGraph(AgentState)
graph.add_node("req", req_node)
graph.add_edge(START, "req")
graph.add_edge("req", END)

app = graph.compile()

user_input = input("Enter: ")
app.invoke({"messages": [HumanMessage(content=user_input)]})

