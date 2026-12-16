import asyncio

import streamlit as st
from transformers import pipeline

from searchAgent import agent


MODEL_NAME = "HuggingFaceTB/SmolLM2-360M-Instruct"


@st.cache_resource
def load_text_generator():
    return pipeline(
        "text-generation",
        model=MODEL_NAME,
        device="cpu",
    )


st.set_page_config(page_title="NLP Search Agent", page_icon="🔎")
st.title("NLP Search Agent")
st.write("Generate text locally or search the web for an answer.")
st.caption("Educational project demo.")

mode = st.radio(
    "Choose a feature",
    ["Local text generation", "Web search"],
    horizontal=True,
)

if mode == "Local text generation":
    prompt = st.text_area("Enter a prompt")

    if st.button("Generate response", type="primary"):
        if not prompt.strip():
            st.warning("Enter a prompt first.")
        else:
            with st.spinner("Generating response..."):
                generator = load_text_generator()
                messages = [{"role": "user", "content": prompt.strip()}]
                result = generator(
                    messages,
                    max_new_tokens=120,
                    do_sample=True,
                    temperature=0.7,
                )
                generated_messages = result[0]["generated_text"]

            st.subheader("Generated response")
            st.write(generated_messages[-1]["content"])

else:
    question = st.text_area("What would you like to search for?")

    if st.button("Search the web", type="primary"):
        if not question.strip():
            st.warning("Enter a question first.")
        else:
            with st.spinner("Searching and preparing an answer..."):
                result = asyncio.run(agent.run(question.strip()))

            st.subheader("Answer")
            st.write(result.output)