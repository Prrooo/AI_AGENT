from typing import List, TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    value:List[int]
    name:str
    result:str

def process_node(state:AgentState)->AgentState:
    """ This node print the name and sum of all the values in the state """
    state["result"]=f"Hello {state["name"]}, total sum = {sum(state["value"])} "
    return state

graph = StateGraph(AgentState)

graph.add_node("process",process_node)
graph.set_entry_point("process")
graph.set_finish_point("process")

app=graph.compile()

res=app.invoke({"value":[1,2,3],"name":"Harsh","result":""})
print(res["result"])


