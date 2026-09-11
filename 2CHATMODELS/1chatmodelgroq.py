from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
#     Lower temperature
#         ↓
# More deterministic / focused
#         ↓
# Similar answer each time


# Higher temperature
#         ↓
# More variation / randomness
#         ↓
# Potentially different answers each time
)

response = llm.invoke("What is RAG?, in 20 words or less, and provide a simple example.")
print(response.content)
# response isn't just a Python string.
# LangChain's chat model returns an AIMessage object.