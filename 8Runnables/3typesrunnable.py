
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableSequence,
    RunnableParallel,
    RunnableLambda
)
from dotenv import load_dotenv

load_dotenv()

# 1. Model and parser
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

parser = StrOutputParser()

# 2. Prompts
joke_prompt = PromptTemplate(
    template="Generate one short funny joke about {topic}.",
    input_variables=["topic"]
)

explain_prompt = PromptTemplate(
    template="Explain this joke in simple words: {joke}",
    input_variables=["joke"]
)

rating_prompt = PromptTemplate(
    template="Rate this joke out of 10 and explain briefly: {joke}",
    input_variables=["joke"]
)

# 3. RunnableSequence
joke_chain = RunnableSequence(
    joke_prompt,
    model,
    parser
)

# 4. RunnableLambda
def uppercase_joke(joke):
    return joke.upper()

uppercase_chain = RunnableLambda(uppercase_joke)

# 5. Explanation and rating chains
explain_chain = explain_prompt | model | parser
rating_chain = rating_prompt | model | parser

# 6. RunnableParallel
parallel_chain = RunnableParallel(
    explanation=explain_chain,
    rating=rating_chain
)

# 7. Combine all three
final_chain = (
    joke_chain
    | uppercase_chain
    | parallel_chain
)

# 8. Run
result = final_chain.invoke({
    "topic": "programmers"
})

print("Explanation:", result["explanation"])
print("Rating:", result["rating"])
