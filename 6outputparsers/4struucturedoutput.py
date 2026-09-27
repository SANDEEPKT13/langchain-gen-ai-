from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema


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


# ============================================================
# 2. DEFINE THE OUTPUT SCHEMA
# ============================================================

# ResponseSchema defines which fields we want
# in the final structured response.
schema = [

    ResponseSchema(
        name="name",
        description="Name of the fictional character"
    ),

    ResponseSchema(
        name="age",
        description="Age of the fictional character"
    ),

    ResponseSchema(
        name="city",
        description="City of the fictional character"
    )
]


# ============================================================
# 3. CREATE STRUCTURED OUTPUT PARSER
# ============================================================

# The parser uses our schemas to:
# 1. Generate formatting instructions for the LLM
# 2. Parse the LLM response into a Python dictionary
parser = StructuredOutputParser.from_response_schemas(schema)


# ============================================================
# 4. CREATE PROMPT
# ============================================================

template1 = PromptTemplate(

    template="""
    Give me the name, age and city of a fictional character.

    {format_instruction}
    """,

    # No input is required from the user
    input_variables=[],

    # Automatically insert parser-generated formatting instructions
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    },
)


# ============================================================
# 5. CREATE FINAL PROMPT
# ============================================================

# .invoke({}) creates a PromptValue.
# Empty {} because we have no input_variables.
prompt = template1.invoke({})


# ============================================================
# 6. SEND PROMPT TO MODEL
# ============================================================

model_response = model.invoke(prompt)


# ============================================================
# 7. PARSE THE RESPONSE
# ============================================================

# model_response.content = text returned by LLM
#
# parser.parse() converts the structured text/JSON
# into a Python dictionary.
result = parser.parse(model_response.content)


print(result)
print(type(result))