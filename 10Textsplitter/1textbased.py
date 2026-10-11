
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Artificial Intelligence is transforming technology.
Machine Learning allows computers to learn from data.
Deep Learning uses neural networks to solve complex problems.
Generative AI can create text, images, and code.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=70,
    chunk_overlap=10
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i+1}: {chunk}")




# doc.loader +textsplitting 

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Load PDF
loader = PyPDFLoader("research_paper.pdf")
documents = loader.load()

print("Total PDF pages:", len(documents))

# Step 2: Create text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

# Step 3: Split PDF documents
chunks = splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# Step 4: Print chunks
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    print("Content:", chunk.page_content)
    print("Metadata:", chunk.metadata)
