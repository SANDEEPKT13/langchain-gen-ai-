from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
#  HuggingFaceEndpoint this is used to connect to the HuggingFace API endpoint for chat models. The ChatHuggingFace class is used to create a chat model instance that can interact with the HuggingFace API.

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b",
    task="text-generation"

)

model = ChatHuggingFace(llm=llm)

response = model.invoke("capital of France")  # This will send the prompt "capital of France" to the model and return the response.

print(response.content)  # Print the response from the model







# import os
# from dotenv import load_dotenv
# from huggingface_hub import InferenceClient

# load_dotenv()

# client = InferenceClient(
#     api_key=os.environ["HUGGINGFACEHUB_API_TOKEN"]
# )

# response = client.chat.completions.create(
#     model="openai/gpt-oss-120b",
#     messages=[
#         {
#             "role": "user",
#             "content": "What is the capital of France?"
#         }
#     ]
# )

# print(response.choices[0].message.content)