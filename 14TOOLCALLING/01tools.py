from langchain_community.tools import DuckDuckGoSearchRun
from langchain_groq import ChatGroq

search = DuckDuckGoSearchRun()

result = search.invoke("What is Agentic AI?")

print(result)


# how to give tools to llm from langchain_groq import ChatGroq
# from langchain_community.tools import DuckDuckGoSearchRun

# llm = ChatGroq(model="openai/gpt-oss-20b")

# search = DuckDuckGoSearchRun()

# tools = [search]

# llm_with_tools = llm.bind_tools(tools)






# A Shell Tool allows an LLM or agent to execute terminal commands through a Python application.
from langchain_community.tools import ShellTool

shell = ShellTool()

result = shell.invoke("dir")

print(result)