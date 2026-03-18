import os
from typing import TypedDict, List
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.graph import StateGraph, START, END
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key=os.getenv("HUGGINGFACEHUB_API_TOKEN")

class AgentState(TypedDict):
    messages: List[BaseMessage]

hf_llm = HuggingFaceEndpoint(
    model="mistralai/Mistral-7B-Instruct-v0.2",  
    temperature=0.7,
    max_new_tokens=128,
)


llm = ChatHuggingFace(llm=hf_llm)


def process(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    print(f"\nAI: {response.content}")

    return {
        "messages": state["messages"] + [response]
    }


graph = StateGraph(AgentState)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)

agent = graph.compile()

messages: List[BaseMessage] = []

while True:
    user_input = input("Enter: ")
    if user_input.lower() == "exit":
        break

    messages.append(HumanMessage(content=user_input))
    result = agent.invoke({"messages": messages})
    messages = result["messages"]

