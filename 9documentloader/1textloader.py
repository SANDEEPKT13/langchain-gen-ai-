
from langchain_community.document_loaders import TextLoader

# Create loader
loader = TextLoader(
    "notes.txt",
    encoding="utf-8"
)

# Load documents
docs = loader.load()

print("Total documents:", len(docs))

for doc in docs:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)







#  py pdf loader



# from langchain_community.document_loaders import PyPDFLoader

# # Step 1: Load PDF
# loader = PyPDFLoader("research_paper.pdf")

# # Step 2: Extract documents
# docs = loader.load()

# # Step 3: Print results
# print(docs)