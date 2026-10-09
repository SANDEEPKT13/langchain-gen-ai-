from langchain_community.document_loaders import WebBaseLoader

# Step 1: Create loader
loader = WebBaseLoader(
    "https://www.flipkart.com/kitchen-cookware-serveware/water-bottles-flasks/pr?sid=upp%2C3t7&marketplace=FLIPKART&sort=popularity&p%5B%5D=facets.price_range.from%3D199&p%5B%5D=facets.price_range.to%3DMax&hpid=P38V8RwbJ7CROgRUUu4eCap7_Hsxr70nj65vMAAFKlc%3D&ctx=eyJjYXJkQ29udGV4dCI6eyJhdHRyaWJ1dGVzIjp7InZhbHVlQ2FsbG91dCI6eyJtdWx0aVZhbHVlZEF0dHJpYnV0ZSI6eyJrZXkiOiJ2YWx1ZUNhbGxvdXQiLCJpbmZlcmVuY2VUeXBlIjoiVkFMVUVfQ0FMTE9VVCIsInZhbHVlcyI6WyJGcm9tIOKCuTE5OSJdLCJ2YWx1ZVR5cGUiOiJNVUxUSV9WQUxVRUQifX0sImhlcm9QaWQiOnsic2luZ2xlVmFsdWVBdHRyaWJ1dGUiOnsia2V5IjoiaGVyb1BpZCIsImluZmVyZW5jZVR5cGUiOiJQSUQiLCJ2YWx1ZSI6IkJPVEZGRzZLVUdNWUZTWkciLCJ2YWx1ZVR5cGUiOiJTSU5HTEVfVkFMVUVEIn19LCJ0aXRsZSI6eyJtdWx0aVZhbHVlZEF0dHJpYnV0ZSI6eyJrZXkiOiJ0aXRsZSIsImluZmVyZW5jZVR5cGUiOiJUSVRMRSIsInZhbHVlcyI6WyJXYXRlciBCb3R0bGVzIl0sInZhbHVlVHlwZSI6Ik1VTFRJX1ZBTFVFRCJ9fX19fQ%3D%3D"
)

# Step 2: Load website content
docs = loader.load()

# Step 3: Print results
print(docs[0].page_content)
print((len(docs)))





# Extracting only specific HTML elements
# Sometimes websites contain unnecessary text, such as navigation menus, footers, and advertisements.
# We can use BeautifulSoup's SoupStrainer to extract specific HTML elements.


# import bs4
# from langchain_community.document_loaders import WebBaseLoader

# loader = WebBaseLoader(
#     web_paths=["https://example.com"],
#     bs_kwargs={
#         "parse_only": bs4.SoupStrainer(
#             class_="article-content"
#         )
#     }
# )

# docs = loader.load()