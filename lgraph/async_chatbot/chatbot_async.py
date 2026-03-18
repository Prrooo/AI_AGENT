from langgraph.graph import StateGraph, START
from dotenv import load_dotenv
from typing import TypedDict,Annotated
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_groq import ChatGroq
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()  
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7,
    timeout=30,
    # max_tokens=128
)

client = MultiServerMCPClient(
    {
        "arith": {
            "transport": "stdio",
            "command": "python3",          
            "args":["/home/hack/Desktop/internship/testproject/lgraph/async_chatbot/tools_mcp.py"]
        }
    }
)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

async def build_graph():
    tools = await client.get_tools()
    print(tools)
    llm_with_tools = llm.bind_tools(tools)

    async def chat_node(state: ChatState):
        messages = state["messages"]
        response = await llm_with_tools.ainvoke(messages)
        return {'messages': [response]}

    tool_node = ToolNode(tools)
    graph = StateGraph(ChatState)
    graph.add_node("chat_node", chat_node)
    graph.add_node("tools", tool_node)
    graph.add_edge(START, "chat_node")
    graph.add_conditional_edges("chat_node", tools_condition)
    graph.add_edge("tools", "chat_node")
    chatbot = graph.compile()
    return chatbot

async def main():
    chatbot = await build_graph()
    result = await chatbot.ainvoke({
    "messages": [
        SystemMessage(
            content=(
                "You are a personal finance assistant. "
                "When a tool returns expense data, "
                "present it clearly as the user's expenses. "
                "Do not explain assumptions unless asked."
            )
        ),
        HumanMessage(
            content="Give me all my expenses from 1 Nov to 30 Nov"
        )
    ]
})

    print(result['messages'][-1].content)

if __name__ == '__main__':
    asyncio.run(main())
