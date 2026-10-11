
# we can custom made dataloaders by inheriting the BaseLoader class and implementing the load method.
#  The load method should return a list of Document objects. Each Document object should have a 
# page_content attribute that contains the content of the document, and a metadata attribute that
#  contains any metadata associated with the document.