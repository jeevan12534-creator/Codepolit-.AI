import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

try:
    for key in ["OPENAI_API_KEY", "OPENAI_API_BASE", "OPENAI_MODEL"]:
        if key in st.secrets:
            os.environ[key] = st.secrets[key]
except Exception:
    pass

from agents.manager import AIManager

st.set_page_config(page_title="CODEPILOT-AI", page_icon="logo.png", layout="centered")
st.logo("logo.png")

col1, col2 = st.columns([1, 6])
with col1:
    st.image("logo.png", width=70)
with col2:
    st.title("CODEPILOT-AI")
    st.caption("Your Multi-Agent AI Coding Assistant")

with st.sidebar:
    st.header("Settings")
    mode = st.selectbox(
        "Assistant Mode",
        ["General Coding Help", "Write Code", "Debug & Fix Error", "Explain Code"],
    )
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if "ai" not in st.session_state:
    st.session_state.ai = AIManager()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a coding question or paste an error..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    full_prompt = f"Mode: {mode}\n\nUser Request:\n{prompt}"

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = st.session_state.ai.ask_ai(full_prompt)
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})