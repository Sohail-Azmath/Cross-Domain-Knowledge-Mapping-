import streamlit as st
from sentence_transformers import SentenceTransformer, util
import pandas as pd

st.markdown("<h2 style='color:#9467bd;'>Semantic Search 🔍</h2>", unsafe_allow_html=True)
df = st.session_state.get("df", None)
if df is not None:
    columns = df.columns.tolist()
    text_column = st.selectbox("Choose column for semantic search:", columns)
    user_query = st.text_input("Enter your semantic search query:")
    if 'model' not in st.session_state:
        st.session_state.model = SentenceTransformer("all-MiniLM-L6-v2")
    if st.button("Semantic Search") and user_query:
        sentences = df[text_column].dropna().astype(str).tolist()
        embeddings = st.session_state.model.encode(sentences, convert_to_tensor=True)
        query_embedding = st.session_state.model.encode(user_query, convert_to_tensor=True)
        cosine_scores = util.cos_sim(query_embedding, embeddings)[0].cpu().numpy()
        top_n = min(10, len(sentences))
        top_indices = cosine_scores.argsort()[-top_n:][::-1]
        st.success("Top semantic matches:")
        for idx in top_indices:
            st.markdown(f"**{sentences[idx]}** <span style='color:#48cae4;'>(Score: {cosine_scores[idx]:.3f})</span>", unsafe_allow_html=True)
else:
    st.warning("No dataset found. Please upload a CSV in the Upload page first.")
