from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# chat_template = ChatPromptTemplate([                      this tghing does not work because it is not a valid way to create a chat prompt template
#     SystemMessage(content='You are a helpful {domain} expert.'),
#     HumanMessage(content='Hello! I have a question about {topic}.'),

# ])

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert.'),
    ('human', 'Hello! I have a question about {topic}.')
])

prompt = chat_template.invoke({
    "domain": "AI/ML",
    "topic": "RAG (Retrieval-Augmented Generation)"
})

print(prompt)