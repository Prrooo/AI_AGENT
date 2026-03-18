from typing import TypedDict
from langgraph.graph import END, START, StateGraph

class AgentState(TypedDict):
    a:int
    b:int
    c:int
    expression:str
    discriminant:float
    res:str

graph = StateGraph(AgentState)

def showEq(state:AgentState):
    expression=f" {state["a"]}x2 {state["b"]}x {state["c"]} " 
    return {"expression":expression} 

def findDet(state:AgentState):
    discriminant=state['b']*state['b'] - 4*state['a']*state['c']
    print(discriminant)
    return {'discriminant':discriminant}

def conditional_node(state:AgentState):
    if state['discriminant']==0:
        return "one solution"
    elif state['discriminant']>0:
        return "two solution"
    return "no solution"

def one_solution(state:AgentState):
    res=f"Only one solution is possible for {state['expression']} with discriminant = {state['discriminant']}"
    return {'res':res}

def no_solution(state:AgentState):
    res=f"no solution is possible for {state['expression']} with discriminant = {state['discriminant']}"
    return {'res':res}

def two_solution(state:AgentState):
    res=f"two solution is possible for {state['expression']} with discriminant = {state['discriminant']}"
    return {'res':res}

def final_node(state:AgentState):
    print(state['res'])


graph.add_node("show_equation",showEq)
graph.add_node("solve_expression",findDet)
graph.add_node("one",one_solution)
graph.add_node("two",two_solution)
graph.add_node("zero",no_solution)
graph.add_node("final_node",final_node)

graph.add_edge(START,"show_equation")
graph.add_edge("show_equation","solve_expression")
graph.add_conditional_edges(
    "solve_expression",
    conditional_node,
    {
        'one solution':"one",
        'two solution':'two',
        'no solution':'zero'
    }
)
graph.add_edge("one","final_node")
graph.add_edge("two","final_node")
graph.add_edge("zero","final_node")
graph.add_edge('zero',END)


app=graph.compile()

user_input: AgentState = {
    'a': 4,
    'b': -5,
    'c': -4,
    'expression': "",
    'discriminant': 0.0,
    'res': ""
}

app.invoke(user_input)

