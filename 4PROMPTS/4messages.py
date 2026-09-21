from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate, load_prompt
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Hello! what is rag in 50 words?")
    
]

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))
print(messages)


#  this all to understand about the langchain core messages tool 