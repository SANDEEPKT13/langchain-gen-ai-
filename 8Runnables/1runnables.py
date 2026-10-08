from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatGroq(
    model="openai/gpt-oss-20b"
)

prompt = PromptTemplate(
    template="Explain {topic} in simple words.",
    input_variables=["topic"]
)

parser = StrOutputParser()

chain = prompt | model | parser          # (chain = prompt | model | parser) is itself also a Runnable.

result = chain.invoke({
    "topic": "Neural Networks"
})

print(result)


# {"topic": "Neural Networks"}
#           ↓
#       PromptTemplate
#           ↓
# "Explain Neural Networks in simple words."
#           ↓
#         Model
#           ↓
#       AIMessage
#           ↓
#    StrOutputParser
#           ↓
#        string



# ecause LangChain gives Runnables a common interface. You'll frequently see:  invoke batch , stream


# There are several Runnable concepts you'll encounter, but the high-yield ones for you are:
# RunnableSequence → run things one after another
# RunnableParallel → run multiple branches
# RunnableLambda → turn a normal Python function into a Runnable
# RunnablePassthrough → pass input forward unchanged
# RunnableBranch → conditional routing