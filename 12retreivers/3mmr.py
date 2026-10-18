from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Step 1: Create documents
docs = [
    Document(page_content="Python is a popular programming language."),
    Document(page_content="Python is widely used for programming."),
    Document(page_content="Python is a high-level programming language."),
    Document(page_content="Python is used for machine learning and AI."),
    Document(page_content="Python is used for web development with Django.")
]

# Step 2: Create embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Step 3: Create vector database
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings
)

# Step 4: Create MMR retriever
retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 3,
        "fetch_k": 5,
        "lambda_mult": 0.5
    }
)

# Step 5: Retrieve documents
results = retriever.invoke("Tell me about Python programming")

for i, doc in enumerate(results):
    print(f"Document {i+1}: {doc.page_content}")