from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

from dotenv import load_dotenv

import streamlit as st

load_dotenv()  # Load environment variables from .env file


st.header("Chat with TinyLlama Model")

user_input = st.text_input('Enter your prompt:')

if st.button("Ask"):
    llm = HuggingFacePipeline.from_model_id(
        model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        task="text-generation",
        pipeline_kwargs={"temperature": 0.7, "max_new_tokens": 150}
    )

    model = ChatHuggingFace(llm=llm)

    response = model.invoke(user_input)  # This will send the prompt to the model and return the response.
    st.write(response.content)  # Display the response from the model


