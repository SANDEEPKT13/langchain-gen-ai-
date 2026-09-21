from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate, load_prompt
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

# ---------------- MODEL ----------------

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7
)

# ---------------- STREAMLIT UI ----------------

st.header("Research Paper Explainer")

paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

style_input = st.selectbox(
    "Select Explanation Style",
    [
        "Beginner-Friendly",
        "Technical",
        "Code-Oriented",
        "Mathematical"
    ]
)

length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)"
    ]
)

# ---------------- DYNAMIC PROMPT ----------------
template = load_prompt("research_prompt_template.json")
# ---------------- GENERATE ----------------

#  here we are do two time nvoke but by sing chain we can do it in one time but here we are doing it in two time invoke first we are generating prompt and then we are sending that prompt to model for getting the result
# if st.button("Explain Paper"):

#     prompt = template.invoke({
#         "paper_input": paper_input,
#         "style_input": style_input,
#         "length_input": length_input
#     })

#     result = model.invoke(prompt)

#     st.write(result.content)\


#  by using chain 
if st.button("Explain Paper"):
    chain = template | model  # Create a chain that first generates the prompt and then invokes the model

    result = chain.invoke({
    "paper_input": paper_input,
    "style_input": style_input,
    "length_input": length_input
    
    })

    st.write(result.content)