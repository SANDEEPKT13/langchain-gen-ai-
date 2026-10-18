from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Step 1: Create documents
docs = [
    Document(page_content="Python is a programming language."),
    Document(page_content="Machine learning allows computers to learn from data."),
    Document(page_content="Deep learning uses neural networks."),
    Document(page_content="React is a JavaScript library for building UI."),
    Document(page_content="ChromaDB is a vector database.")
]

# Step 2: Create embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Step 3: Store documents in ChromaDB
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings
)

# Step 4: Convert vector store into retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 2}
)

# Step 5: Retrieve relevant documents
# Here:
# - as_retriever() converts the vector store into a retriever interface.
# - search_type="similarity" means retrieve documents based on semantic similarity.
# - search_kwargs={"k": 2} means return the top 2 matching documents.

# Step 5: Retrieve relevant documents
result = retriever.invoke(
    "What is machine learning?"
)

for doc in result:
    print(doc.page_content)