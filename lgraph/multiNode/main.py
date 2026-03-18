from typing import List, TypedDict
from langgraph.graph import StateGraph 

class AgentState(TypedDict):
    name:str
    age:int
    skills:List[str]
    final:str

def first_node(state:AgentState)->AgentState:
    state["final"]=f'{state["name"]}, welcome to the system, '
    return state

def second_node(state:AgentState)->AgentState:
    state["final"]=state["final"]+ f"You are {state["age"]} years old! "
    return state

def third_node(state:AgentState)->AgentState:
    state["final"]=state["final"] + f"You have skills in: "
    for i in state["skills"]:
        state["final"]+=f"{i}, "
    return state

graph = StateGraph(AgentState)

graph.add_node("first",first_node)
graph.add_node("second",second_node)
graph.add_node("third",third_node)

graph.add_edge("first","second")
graph.add_edge("second","third")

graph.set_entry_point("first")
graph.set_finish_point("third")

app = graph.compile()

res=app.invoke({"name":"Harsh","age":22,"skills":["python","rust","c++","javascript"],"final":""})

print(res["final"])
