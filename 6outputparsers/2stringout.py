from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser




load_dotenv()

# 1. Create Hugging Face endpoint
llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b",
    task="text-generation",
)

# 2. Wrap it as a chat model
model = ChatHuggingFace(llm=llm)


# Template 1
template1 = PromptTemplate(
    input_variables=["topic"],
    template="Write a detailed report on {topic}",
)

# Template 2
template2 = PromptTemplate(
    input_variables=["text"],
    template="Write a 5 line summary of the following text:\n{text}",
)



parser = StrOutputParser()

chain  =   template1 | model | parser | template2 | model | parser

result3  = chain.invoke({
    "topic": "Climate Change"
})

print(result3)