from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

# Load environment variables
load_dotenv()


# ==========================================
# 1. MODEL
# ==========================================

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)


# ==========================================
# 2. OUTPUT PARSER
# ==========================================

parser = StrOutputParser()


# ==========================================
# 3. PROMPT FOR NOTES
# ==========================================

prompt1 = PromptTemplate(
    template="Generate short and simple notes about the following topic: {text}",
    input_variables=["text"]
)


# ==========================================
# 4. PROMPT FOR QUIZ
# ==========================================

prompt2 = PromptTemplate(
    template="Generate 5 short question-answer pairs about the following topic: {text}",
    input_variables=["text"]
)


# ==========================================
# 5. PROMPT FOR MERGING
# ==========================================

prompt3 = PromptTemplate(
    template="""
Merge the following notes and quiz into a single well-formatted response.

NOTES:
{notes}

QUIZ:
{quiz}
""",
    input_variables=["notes", "quiz"]
)


# ==========================================
# 6. PARALLEL CHAIN
# ==========================================

parallel_chain = RunnableParallel(
    notes=prompt1 | model | parser,
    quiz=prompt2 | model | parser
)


# ==========================================
# 7. MERGE CHAIN
# ==========================================

merge_chain = prompt3 | model | parser


# ==========================================
# 8. FINAL CHAIN
# ==========================================

chain = parallel_chain | merge_chain


# ==========================================
# 9. RUN CHAIN
# ==========================================

chain_result = chain.invoke({
    "text": "space exploration"
})


# ==========================================
# 10. PRINT RESULT
# ==========================================

print(chain_result)
chain.get_graph().print_ascii()  # this line gives graph of chain in ascii format