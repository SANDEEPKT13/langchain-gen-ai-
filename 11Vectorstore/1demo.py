from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

# 1. Create documents
documents = [
    Document(page_content="Python is a programming language."),
    Document(page_content="Dogs are loyal animals."),
    Document(page_content="Cats are popular pets.")
]

# 2. Create embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 3. Create Chroma vector store
vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="my_documents",
    persist_directory="./chroma_db"
)

# 4. Search
query = "Which animals are good pets?"

results = vector_store.similarity_search(
    query,
    k=2
)

# 5. Print results
for doc in results:
    print(doc.page_content)




# Understand the important lines
# Chroma.from_documents()
# Takes documents, generates embeddings using the supplied model, and stores them in ChromaDB.
# persist_directory="./chroma_db"
# Saves the database on your disk, so your stored documents can be reused after restarting the program.
# similarity_search(query, k=2)
# Converts the query into an embedding and retrieves the two most similar documents.