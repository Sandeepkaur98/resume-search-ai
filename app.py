import streamlit as st
from embedding import get_embedding
from vector_store import store_embedding, search_embedding
from utils import extract_text_from_pdf

st.title("AI Resume Search System")

# Upload resumes
uploaded_files = st.file_uploader("Upload Resumes", accept_multiple_files=True)

if uploaded_files:
    for file in uploaded_files:
        text = extract_text_from_pdf(file)
        embedding = get_embedding(text)
        store_embedding(embedding, file.name)
    
    st.success("Resumes uploaded and processed!")

# Search
query = st.text_input("Search Candidates")

if query:
    query_embedding = get_embedding(query)
    results = search_embedding(query_embedding)

    st.subheader("Top Matches:")

    for res in results:
        st.write(f"📄 {res[1]}")
        st.write(f"🔍 Score: {res[0]:.4f}")
        st.write(f"🔍 Score: {res['score']:.4f}")
        st.write("---")