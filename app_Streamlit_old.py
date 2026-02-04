import streamlit as st
from rag_chain import get_rag_chain

from dotenv import load_dotenv
import os

load_dotenv()




st.set_page_config(page_title="Tamil RAG Assistant")
st.title("🌱 Tamil Agriculture RAG Assistant")

rag_chain = get_rag_chain()

query = st.text_input("உங்கள் கேள்வியை உள்ளிடவும்")

if st.button("Get Answer"):
    if query:
        answer = rag_chain.invoke(query).content
        st.success(answer)
