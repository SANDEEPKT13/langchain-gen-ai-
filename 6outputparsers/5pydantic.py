from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field


load_dotenv()


# ============================================================
# 1. CREATE HUGGING FACE LLM
# ============================================================

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b",
    task="text-generation",
)


# Wrap the Hugging Face LLM as a chat model
model = ChatHuggingFace(llm=llm)

class Person(BaseModel):
    name: str = Field(..., description="Name of the person")
    age: int = Field(..., description="Age of the person")
    city: str = Field(..., description="City of the person")

parser = PydanticOutputParser(pydantic_object=Person)

template1 = PromptTemplate(
    template='give me the name age and city of a fictional characters in the format {format_instruction}',
    input_variables=[],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

prompt = template1.invoke({})
result = model.invoke(prompt)

parsed_result = parser.parse(result.content)  # this line give final json result in dict format
print(parsed_result)