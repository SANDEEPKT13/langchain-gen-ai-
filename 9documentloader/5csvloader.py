from langchain_community.document_loaders import CSVLoader

# Step 1: Create loader
loader = CSVLoader(file_path="students.csv")

# Step 2: Load CSV
docs = loader.load()

# Step 3: Print documents
print(docs)


# it will load the CSV file and print the documents. Each document will contain the content of a row in the CSV file, along with metadata such as the row number and column names.
# if csv file has 100 rows, then len(docs) = 100. Each document will have the content of a row in the CSV file, along with metadata such as the row number and column names.