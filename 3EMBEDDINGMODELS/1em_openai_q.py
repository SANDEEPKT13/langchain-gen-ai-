# from langchain_openai import OpenAIEmbeddings
# from dotenv import load_dotenv

# load_dotenv()  # Load environment variables from .env file

# openai_embeddings = OpenAIEmbeddings(
#     model="text-embedding-3-large",
#     dimensions=30
#     )

# result = openai_embeddings.embed_query("delhi is capital of india")  # This will send the query to the OpenAI embeddings model and return the embedding vector.
# # print(str(result))  # Print the embedding vector.
# print(result)  # Print the embedding vector.

#  above code is for open ai embeddings model, but we can also use huggingface embeddings model as below


from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

result = embeddings.embed_query(
    "Delhi is the capital of India"
)

print(result)
print(len(result))