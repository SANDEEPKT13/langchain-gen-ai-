from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate, load_prompt
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template='generate 5 short interesting facts about {topic} in 10 word or less .',
    input_variables=["topic"],
    partial_variables={},
)

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

parser = StrOutputParser()

chain = prompt | model | parser

chain_result = chain.invoke({"topic": "space exploration"});

print(chain_result)  # this line give final result in string format

chain.get_graph().print_ascii() # this line give graph of chain in ascii format