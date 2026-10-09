from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_community.document_loaders import WebBaseLoader
from dotenv import load_dotenv
load_dotenv()



loader = WebBaseLoader(
    "https://www.flipkart.com/snapple-tag-stainless-steel-water-bottle-single-wall-isi-certified-1000-ml/p/itm878eb867fe385?pid=BOTGS24Q5NGXYHPH&lid=LSTBOTGS24Q5NGXYHPHXV3JNY&marketplace=FLIPKART&store=upp%2F3t7&spotlightTagId=default_BestsellerId_upp%2F3t7&srno=b_1_19&otracker=browse&fm=organic&iid=82908ded-baa8-4c21-839e-c5c3bf28fb4f.BOTGS24Q5NGXYHPH.SEARCH&ppt=browse&ppn=browse&ssid=zwnro52gy80000001791555829242&ov_redirect=true&ov_redirect=true"
)

docs = loader.load()

model = ChatGroq(
    model="openai/gpt-oss-20b"
)

prompt = PromptTemplate(
    template="""
Answer the question using only the following context.

Context:
{context}

Question:
{question}
""",
    input_variables=["context", "question"]
)

parser = StrOutputParser()

chain = prompt | model | parser          # (chain = prompt | model | parser) is itself also a Runnable.

result = chain.invoke({
    "context": docs[0].page_content[:12000],
    "question": "What is cost of the bottle?"
})
print(result)