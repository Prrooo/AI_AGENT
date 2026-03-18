from typing import TypedDict, List
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    values: List[int]
    operations:str
    result:str

def process_node(state:AgentState)->AgentState:
    if state["operations"]=="*":
        ans=1
        for i in state["values"]:
            ans*=i
        state["result"]=f"Hii {state["name"]}, your answer is: {ans}"
    else:
        state["result"]=f"Hii {state["name"]}, your answer is: {sum(state["values"])}"

    return state

graph=StateGraph(AgentState)

graph.add_node("process",process_node)
graph.set_entry_point("process")
graph.set_finish_point("process")

app=graph.compile()

resSum=app.invoke({"name":"Harsh","values":[1,2,3],"operations":"+","result":""})
resMul=app.invoke({"name":"Prince","values":[1,2,3,2],"operations":"*","result":""})
print(resSum["result"])
print(resMul["result"])
