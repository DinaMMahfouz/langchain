from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from tavily import TavilyClient

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage

tavily=TavilyClient()
@tool
def search(query: str) -> str:
    """ Tool that searches over internet
    Args:
        query (str): The query to search for
    Returns:
        str: The search results
    """
    print(f"Searching for {query}...")
    return tavily.search(query=query, limit=3)

llm = ChatOllama(temperature=0, model="llama3.2")
tools=[search]
agent = create_agent(llm, tools)


def main():
    print("Hello from langchain-course!")
    result=agent.invoke({"messages": [HumanMessage(content="search for  3 job postings on linkedin for AI Engineers in Egypt")], "tool_input": {"query": "AI Engineers in Egypt"}})
    print(result)
 
    #llm = ChatOpenAI(temperature=0, model="gpt-5")

if __name__ == "__main__":
    main()
