import streamlit as st
from agents.manager import AIManager

st.set_page_config(page_title="CODEPILOT-AI", page_icon="🤖", layout="centered")

st.title("🤖 CODEPILOT-AI")
st.caption("Your Multi-Agent AI Coding Assistant")

# Sidebar with task modes and clear button
with st.sidebar:
    st.header("Settings")
    mode = st.selectbox(
        "Assistant Mode",
        ["General Coding Help", "Write Code", "Debug & Fix Error", "Explain Code"],
    )
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Initialize AI Manager once
if "ai" not in st.session_state:
    st.session_state.ai = AIManager()

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input box at the bottom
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