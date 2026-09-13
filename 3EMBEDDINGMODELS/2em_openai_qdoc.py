from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"    #open soruce huggingface embeddings model
)

documents = [
    "Delhi is the capital of India",
    "Paris is the capital of France",
    "I love playing cricket",
    "Cricket is a popular sport in India"
]

vectors = embedding_model.embed_documents(documents)

print(vectors)
print(len(vectors))
print(vectors[0])  # Print the embedding vector for the first document
print(len(vectors[0]))  # Print the length of the embedding vector for the first document