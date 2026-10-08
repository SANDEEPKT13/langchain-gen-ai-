
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# 1. Model
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

parser = StrOutputParser()

# 2. Joke generation prompt
prompt1 = PromptTemplate(
    template="Generate a short funny joke about {topic}.",
    input_variables=["topic"]
)

# 3. Joke explanation prompt
prompt2 = PromptTemplate(
    template="Explain this joke in simple words: {joke}",
    input_variables=["joke"]
)

# 4. First chain: generate joke
joke_chain = prompt1 | model | parser

# 5. Second chain: explain joke
explain_chain = prompt2 | model | parser

# 6. Combine both chains
final_chain = joke_chain | explain_chain

# 7. Execute
result = final_chain.invoke({
    "topic": "programmers"
})

print(result)




# Understanding the flow
# User Input
# "programmers"


# Chain 1: Joke Generator
# prompt1 | model | parser
# "Why do programmers prefer dark mode? Because light attracts bugs!"


# Chain 2: Joke Explainer
# prompt2 | model | parser
# Explains the double meaning of bugs in programming and insects.


# Final Output: Explanation