from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv


load_dotenv()  # Load environment variables from .env file 


# 1. Create embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 2. Our documents
documents = [
    "Virat Kohli is an Indian cricketer and one of the best batsmen in the world.",

    "Python is a popular programming language used for web development, data science and artificial intelligence.",

    "The Taj Mahal is a famous monument located in Agra, India.",

    "Machine learning allows computers to learn patterns from data and make predictions.",

    "Football is one of the most popular sports in the world and is played between two teams."
]


# 3. Convert documents into vectors
document_vectors = embedding_model.embed_documents(documents)


# 4. User's question
query = "Which programming language is commonly used for AI?"


# 5. Convert query into vector
query_vector = embedding_model.embed_query(query)


# 6. Compare query with every document
scores = cosine_similarity(
    [query_vector],
    document_vectors
)[0]

print(scores)




# 7. Print similarity of every document
for i in range(len(documents)):
    print(f"Document {i + 1}: {scores[i]:.4f}")
    print(documents[i])
    print()


# 8. Find document with highest similarity
best_index = scores.argmax()   # return indes of the document with highest similarity

print("BEST MATCH:")
print(best_index)
print(documents[best_index])

print("Similarity:", scores[best_index])




#  something extra code added for testing purpose
index, score = max(
    enumerate(scores),
    key=lambda x: x[1]
)

print(query)
print(documents[index])
print("Similarity score is:", score)