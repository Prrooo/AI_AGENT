from pathlib import Path
from typing import List, TypedDict, Union
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langgraph.graph import END, START, StateGraph

env_path=Path(__file__).resolve().parent.parent/".env"
load_dotenv(env_path)

class AgentState(TypedDict):
    messages:List[Union[HumanMessage,AIMessage]]



hf_llm = HuggingFaceEndpoint(
    model="mistralai/Mistral-7B-Instruct-v0.2", 
    temperature=0.7,
    max_new_tokens=128,
)


llm = ChatHuggingFace(llm=hf_llm)

def process_node(state:AgentState)->AgentState:
    response=llm.invoke(state["messages"])
    state["messages"].append(AIMessage(content=response.content)) 
    print(f"AI: {response.content}")
    return state

graph=StateGraph(AgentState)
graph.add_node("process",process_node)
graph.add_edge(START,"process")
graph.add_edge("process",END)

app=graph.compile()

chathistory=[]

user_input=input("Enter: ")
while  user_input!="exit":
    chathistory.append(HumanMessage(content=user_input))
    response=app.invoke({"messages":chathistory})
    chathistory=response["messages"]
    user_input=input("Enter: ")


with open('logs.txt','w') as file:
    for message in chathistory:
        if isinstance(message,HumanMessage):
            file.write(f"You: {message.content}\n")
        else:
            file.write(f"AI: {message.content}\n\n")
    file.write("End of Conversation::")

print("Conversation Save on log.txt file")

# user_input=input("Show file: y/n\n")
# if user_input=="y":
#     with open("logs.txt","r") as file:
#         print(file.read())
