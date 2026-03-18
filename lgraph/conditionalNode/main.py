from typing import TypedDict
from langgraph.graph import START,END, StateGraph


class AgentState(TypedDict):
    number1: int
    operation: str
    number2: int
    final: int

def add_node(state:AgentState)->AgentState:
    state["final"]=state["number1"]+state["number2"]
    return state

def sub_node(state:AgentState)->AgentState:
    state["final"]=state["number1"]-state["number2"]
    return state

def decision_node(state:AgentState)-> str:
    """ this node return the edge based on condition """
    if state["operation"]=="+":
        return "add_operation"
    else:
        return "sub_operation"

graph = StateGraph(AgentState)
graph.add_node("adder",add_node)
graph.add_node("subtractor",sub_node)
graph.add_node("router",lambda state:state)

graph.add_edge(START,"router")

graph.add_conditional_edges(
    "router",
    decision_node,
    {
        # Edge :node
        "add_operation":"adder",
        "sub_operation":"subtractor"
    }
)

graph.add_edge("adder",END)
graph.add_edge("subtractor",END)

app=graph.compile()

print(app.invoke({"number1":1,"operation":"+","number2":1,"final":0}))
print(app.invoke({"number1":21,"operation":"-","number2":1,"final":0}))



