from dotenv import load_dotenv

from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

import os
load_dotenv()

@tool
def triple(num: float) -> float:
    """param num: number to triple
    returns: the triple of the number"""
    return float(num * 3)

tools = [TavilySearch(max_results=1), triple]

llm = ChatOpenAI(temperature=0, model="gpt-4o-mini").bind_tools(tools)

if __name__ == "__main__":
    print(llm.invoke("What is the weather in Tokyo?"))