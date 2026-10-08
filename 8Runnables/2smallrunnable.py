from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()


model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

parser = StrOutputParser()

prompt = PromptTemplate(
    template="Generate a short funny joke about {topic}.",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Explain this joke in simple and humour way: {topic}.",
    input_variables=["topic"]
)

joke_chain = prompt | model | parser
explain_chain = prompt2 | model | parser


final_chain = joke_chain | explain_chain

result = final_chain.invoke({
    "topic": "programming"
})

print(result)