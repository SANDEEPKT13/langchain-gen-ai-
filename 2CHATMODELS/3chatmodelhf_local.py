from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs={"temperature": 0.7, "max_new_tokens": 150}
)





model = ChatHuggingFace(llm=llm)

response = model.invoke("capital of France")  # This will send the prompt "capital of France" to the model and return the response.
print(response.content)  # Print the response from the model