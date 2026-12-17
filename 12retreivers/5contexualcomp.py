from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq

from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor

load_dotenv()

# Step 1: Create documents
docs = [
    Document(
        page_content="""
        Machine learning is a subset of AI.
        It is used in healthcare for disease prediction.
        Python is a popular programming language.
        Machine learning is used in finance for fraud detection.
        """
    ),
    Document(
        page_content="""
        Machine learning is used in recommendation systems.
        Netflix recommends movies using ML.
        Deep learning uses neural networks.
        """
    ),
    Document(
        page_content="""
        Machine learning is used in autonomous vehicles.
        It helps identify objects and road conditions.
        JavaScript is used in web development.
        """
    )
]

# Step 2: Embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Step 3: Vector database
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings
)

# Step 4: Base retriever
base_retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

# Step 5: LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# Step 6: Create compressor
compressor = LLMChainExtractor.from_llm(llm)

# Step 7: Contextual compression retriever
compression_retriever = ContextualCompressionRetriever(
    base_retriever=base_retriever,
    base_compressor=compressor
)

# Step 8: Search
query = "What are the applications of machine learning?"

results = compression_retriever.invoke(query)

# Step 9: Print compressed documents
for i, doc in enumerate(results):
    print(f"\nDocument {i+1}")
    print(doc.page_content)


