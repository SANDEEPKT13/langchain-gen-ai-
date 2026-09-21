from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import PromptTemplate, load_prompt
from dotenv import load_dotenv
# import streamlit as st

load_dotenv()

# ---------------- MODEL ----------------

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

chat_history = [
    SystemMessage(content="You are a helpful assistant.")
]

while True:
    user_input = input("you: ")
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ", result.content)


    #  till now we have not given context to it   

print(chat_history)