from typing import TypedDict
from langgraph.graph import StateGraph

class hello_state(TypedDict):
    message:str

def hello_node(state:hello_state) -> hello_state:
    state['message']="Hello " + state['message']
    return state

graph=StateGraph(hello_state)

graph.add_node("hello",hello_node)

graph.set_entry_point("hello")
graph.set_finish_point("hello")

app=graph.compile()

print(app.invoke({"message":"Harsh"}))

test=hello_state({"message":"Prince"})

# print(app.invoke(test))

app.invoke(test)

print(test)

# result will store the updated State
# result=app.invoke({"message":"Harsh"})
# print(result["message"])
