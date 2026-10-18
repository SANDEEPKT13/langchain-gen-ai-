
from langchain_community.retrievers import WikipediaRetriever

# Create Wikipedia retriever
retriever = WikipediaRetriever(
    top_k_results=2,
    lang="en",
    doc_content_chars_max=1000
)

# Search Wikipedia
query = "Artificial Intelligence"

docs = retriever.invoke(query)

# Print results
for i, doc in enumerate(docs):
    print(f"\nDocument {i+1}")
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)