from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

load_dotenv()

# 1. Create documents
docs = [
    Document(page_content="Machine learning allows computers to learn from data."),
    Document(page_content="ML algorithms identify patterns in datasets."),
    Document(page_content="Supervised learning uses labeled examples."),
    Document(page_content="Neural networks are used in deep learning."),
    Document(page_content="AI models make predictions using statistical methods.")
]

# 2. Embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 3. Vector database
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings
)

# 4. Base retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 2}
)

# 5. LLM
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# 6. Prompt for multiple queries
prompt = ChatPromptTemplate.from_template(
    """Generate exactly 3 different search queries
    for the following question.

    Return only the queries, one per line.

    Question: {question}"""
)

# 7. Query generation chain
query_chain = prompt | model | StrOutputParser()

# 8. User question
question = "How do computers learn?"

generated = query_chain.invoke({"question": question})

queries = [
    q.strip().lstrip("123.-) ")
    for q in generated.splitlines()
    if q.strip()
]

# 9. Retrieve for each query
unique_docs = {}

for query in queries:
    print("\nSearching:", query)

    results = retriever.invoke(query)

    for doc in results:
        unique_docs[doc.page_content] = doc

# 10. Final documents
print("\nFinal Retrieved Documents:")

for i, doc in enumerate(unique_docs.values(), 1):
    print(f"{i}. {doc.page_content}")