""""""
# from langchain_core.tools import tool

# @tool
# def multiply(a: int, b: int) -> int:
#     """Multiply two integers and return the result."""

#     return a * b

# result = multiply.invoke({"a": 25, "b": 12})

# print(result)




from langchain_groq import ChatGroq
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

# Initialize the LLM
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Create a custom tool
@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers and return the result."""

    return a * b


# Make the tool available to the LLM
model_with_tools = model.bind_tools([multiply])

# Ask a question
response = model_with_tools.invoke(
    "Use the multiplication tool to calculate 25 times 12 and retun the answer."
)

print(response.tool_calls)
# print(response.content)
# print(response)

# The LLM has only generated the tool call. The function has not been executed yet.


# bind_tools() makes the LLM aware of the tools. It does not automatically execute them.
# 7. Complete tool calling workflow
# Now let's execute the tool and send its result back to the LLM.