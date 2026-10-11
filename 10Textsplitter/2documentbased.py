# What is Document Structure-Based Splitting?
# It means splitting a document based on its logical structure, rather than simply dividing it after a certain number of characters.


# Each section can become a separate chunk while retaining its heading information.
# 2. Types of structure-based splitting
# Splitter	Splits based on
# MarkdownHeaderTextSplitter	Markdown headings (#, ##, ###)
# HTMLHeaderTextSplitter	HTML headings (h1, h2, h3)
# RecursiveJsonSplitter	Nested JSON structure
# PythonCodeTextSplitter	Python code boundaries and separators




from langchain_text_splitters import MarkdownHeaderTextSplitter

text = """
# Artificial Intelligence
AI allows machines to perform intelligent tasks.

## Machine Learning
ML enables computers to learn from data.

## Deep Learning
DL uses neural networks.
"""

headers_to_split_on = [
    ("#", "Header 1"),
    ("##", "Header 2")
]

splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    print("Content:", chunk.page_content)
    print("Metadata:", chunk.metadata)
