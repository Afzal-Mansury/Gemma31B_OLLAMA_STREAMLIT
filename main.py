import os
import streamlit as st
from dotenv import load_dotenv
from ollama import Client

# -------------------------
# Load Environment Variables
# -------------------------
load_dotenv()

API_KEY = os.getenv("OLLAMA_API_KEY")
MODEL_NAME = os.getenv("OLLAMA_MODEL")

if not API_KEY:
    st.error("OLLAMA_API_KEY not found in .env")
    st.stop()

# -------------------------
# Create Ollama Cloud Client
# -------------------------
client = Client(
    host="https://ollama.com",
    headers={
        "Authorization": f"Bearer {API_KEY}"
    }
)

# -------------------------
# Streamlit UI
# -------------------------
st.set_page_config(page_title="Ollama Cloud Chat", page_icon="🤖")

st.title("🤖 Ollama Cloud Chat App")
st.markdown("Using model: `" + MODEL_NAME + "`")

user_prompt = st.text_area("Enter your prompt:")

if st.button("Generate Response"):

    if not user_prompt.strip():
        st.warning("Please enter a prompt.")
        st.stop()

    st.subheader("Model Response:")

    response_container = st.empty()

    full_response = ""

    try:
        for chunk in client.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": user_prompt}],
            stream=True
        ):
            token = chunk["message"]["content"]
            full_response += token
            response_container.markdown(full_response)

    except Exception as e:
        st.error(f"Error: {e}")