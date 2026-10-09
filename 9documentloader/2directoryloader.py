from langchain_community.document_loaders import DirectoryLoader, TextLoader

loader = DirectoryLoader(
    path="documents",
    glob="*.txt",
    loader_cls=TextLoader
)

docs = loader.load()

print(len(docs))

for doc in docs:
    print(doc.page_content)



# project/
# │
# ├── documents/
# │   ├── notes1.txt
# │   ├── notes2.txt
# │   ├── research.pdf
# │   └── python.txt
# │
# └── main.py


# Understanding the code
# 1. path="documents"
# Specifies the folder containing our files.
# 2. glob="*.txt"
# Tells LangChain to select files ending with .txt.
# Examples:
# Pattern	Meaning
# *.txt	All TXT files in the directory
# *.pdf	All PDF files in the directory
# **/*.txt	TXT files in the directory and subdirectories
# **/*.pdf	PDF files in the directory and subdirectories
# 3. loader_cls=TextLoader
# This is important!
# DirectoryLoader selects the files, while TextLoader actually reads their contents.
# Think of it like this:



# Important: Suppose each PDF contains 10 pages.
# Then:
# - 3 PDF files
# - 10 pages per PDF
# - len(docs) = 30


# Parameter	Purpose
# path	Folder location
# glob	File selection pattern
# loader_cls	Loader used to read each file
# recursive	Search subdirectories too
# show_progress	Display loading progress
# silent_errors	Skip files that fail to load, with a warning