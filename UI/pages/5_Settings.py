import streamlit as st
from rag.config import LLM_MODEL

st.title("⚙️ Settings")

st.write("**API URL**")
st.code("http://127.0.0.1:8000")

st.write("**LLM Model**")
st.code(LLM_MODEL)

st.write("**Embedding Model**")
st.code("models/gemini-embedding-001")  # or EMBEDDING_MODEL if imported from config

st.write("**Application Version**")
st.code("Sprint 12")