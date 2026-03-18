from pathlib import Path
from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage 
from langchain_core.tools import tool 
from langchain_huggingface import ChatHuggingFace
from langgraph.graph import END, StateGraph, add_messages
from langgraph.prebuilt import ToolNode
from langchain_huggingface import HuggingFaceEndpoint

env_path=Path(__file__).resolve().parent.parent/".env"
load_dotenv(env_path)

class AgentState(TypedDict):
    messages:Annotated[Sequence[BaseMessage],add_messages]

hf_llm = HuggingFaceEndpoint(
    model="mistralai/Mistral-7B-Instruct-v0.2",
    temperature=0.7,
    max_new_tokens=128,
)

@tool
def sum(a:int,b:int)->int:
    """ This is a addition function to add to two number and return there sum """
    return a+b

@tool
def multiply(a:int,b:int)->int:
    """ This is a multiplication function that multiply to number """ 
    return a*b

@tool
def subtract(a:int,b:int)->int:
    """ Subtract two number """
    return a-b

tools=[sum,multiply,subtract]

llm=ChatHuggingFace(llm=hf_llm).bind_tools(tools)

def process_node(state:AgentState)->AgentState:
    response=llm.invoke(state["messages"])
    return {"messages":[response]} 

def should_continue(state:AgentState):
    last_response=state["messages"][-1]
    if isinstance(last_response,AIMessage) and last_response.tool_calls:
        return "tools"
    return "exit"

graph = StateGraph(AgentState)
graph.add_node("process",process_node)
graph.add_node("tools",ToolNode(tools))

graph.set_entry_point("process")
graph.add_conditional_edges(
    "process",
    should_continue,
    {
        "tools":"tools",
        "exit": END
    }
)

graph.add_edge("tools","process")

app=graph.compile()

# inputs  = {
#     "messages": [
#         ("user", "Add 40 + 12, multiply the result by 6, and tell me a joke.")
#     ]
# }

user_input=input("Enter: ")

inputs : AgentState={
    "messages":[
        HumanMessage(content=user_input)
    ]
}

for event in app.stream(inputs, stream_mode="values"):
    msg = event["messages"][-1]
    msg.pretty_print()


    
