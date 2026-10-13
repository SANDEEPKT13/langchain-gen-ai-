
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

# 1. Create embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 2. Create Chroma vector database
vector_store = Chroma(
    collection_name="my_collection",
    embedding_function=embedding_model,
    persist_directory="./chroma_db"
)

# 3. Create documents with metadata
documents = [
    Document(
        page_content="Python is a programming language.",
        metadata={"source": "python.txt", "topic": "Programming"}
    ),
    Document(
        page_content="Dogs are loyal animals.",
        metadata={"source": "animals.txt", "topic": "Animals"}
    ),
    Document(
        page_content="Cats are popular pets.",
        metadata={"source": "pets.txt", "topic": "Animals"}
    )
]

# 4. Add documents with custom IDs
vector_store.add_documents(
    documents=documents,
    ids=["doc1", "doc2", "doc3"]
)

# 5. Fetch stored documents directly from ChromaDB
stored_data = vector_store.get(
    include=["documents", "metadatas", "embeddings"]
)

print("\n===== STORED DOCUMENTS =====")

for i in range(len(stored_data["ids"])):
    print("\nID:", stored_data["ids"][i])
    print("Text:", stored_data["documents"][i])
    print("Metadata:", stored_data["metadatas"][i])
    print("Embedding:", stored_data["embeddings"][i][:5])
    print("Embedding dimensions:", len(stored_data["embeddings"][i]))

# 6. Similarity search with score
query = "Which animals are good pets?"

results = vector_store.similarity_search_with_score(
    query=query,
    k=2
)

print("\n===== SIMILARITY SEARCH =====")

for doc, score in results:
    print("\nText:", doc.page_content)
    print("Metadata:", doc.metadata)
    print("Distance score:", score)
