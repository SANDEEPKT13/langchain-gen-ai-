
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

# Step 1: Embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Step 2: Semantic splitter
splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile"
)

# Step 3: Text
text = """
Python is a programming language.
Python is widely used in artificial intelligence.
Python has libraries like NumPy and Pandas.

Football is a popular sport.
Players score goals to win matches.
FIFA organizes international tournaments.

Machine Learning helps computers learn from data.
Deep Learning uses neural networks.
"""

# Step 4: Split based on meaning
chunks = splitter.create_documents([text])

# Step 5: Print
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    print(chunk.page_content)
