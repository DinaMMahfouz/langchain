# LangChain: Tool-Calling Agent Practice

A small LangChain agent that decides when to search the web. It uses a **local Llama 3 model through Ollama** and a **Tavily search tool**. The demo task is finding AI Engineer job postings in Egypt.

## What it covers

- Defining a tool with LangChain's `@tool` decorator, where the docstring becomes the tool's description
- `create_agent(llm, tools)` to let the model choose when to call the tool
- Swapping between a local model (`ChatOllama`) and a hosted one (`ChatOpenAI`) without touching the agent code

## Run it

```bash
ollama pull llama3
echo "TAVILY_API_KEY=your-key" > .env   # add OPENAI_API_KEY too if you switch models
uv sync
uv add tavily-python                    # the search client isn't in pyproject.toml yet
uv run main.py
```

Stack: Python 3.11 · LangChain · langchain-ollama · langchain-openai · Tavily · uv
