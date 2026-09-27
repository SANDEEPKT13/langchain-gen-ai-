from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch
from dotenv import load_dotenv

load_dotenv()


# ==========================================
# 1. MODEL
# ==========================================

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

parser = StrOutputParser()


# ==========================================
# 2. SENTIMENT CLASSIFICATION PROMPT
# ==========================================

sentiment_prompt = PromptTemplate(
    template="""
Classify the sentiment of the following feedback.

Feedback: {feedback}

Return ONLY one word:
positive
or
negative
""",
    input_variables=["feedback"]
)


# ==========================================
# 3. POSITIVE RESPONSE PROMPT
# ==========================================

positive_prompt = PromptTemplate(
    template="""
The user gave positive feedback:

{feedback}

Write a short thank-you response.
""",
    input_variables=["feedback"]
)


# ==========================================
# 4. NEGATIVE RESPONSE PROMPT
# ==========================================

negative_prompt = PromptTemplate(
    template="""
The user gave negative feedback:

{feedback}

Write a polite response apologizing and offering help.
""",
    input_variables=["feedback"]
)


# ==========================================
# 5. CREATE RESPONSE CHAINS
# ==========================================

positive_chain = positive_prompt | model | parser

negative_chain = negative_prompt | model | parser


# ==========================================
# 6. CONDITIONAL BRANCH
# ==========================================

branch_chain = RunnableBranch(

    (
        lambda x: x["sentiment"].strip().lower() == "positive",
        positive_chain
    ),

    negative_chain
)

# Test POSITIVE condition
result = branch_chain.invoke({
    "feedback": "I really love this product. It works perfectly!",
    "sentiment": "positive"
})

print(result)