import os
import streamlit as st

for key in ["OPENAI_API_KEY", "OPENAI_API_BASE", "OPENAI_MODEL"]:
    if key in st.secrets:
        os.environ[key] = st.secrets[key]

from agents.manager import AIManager