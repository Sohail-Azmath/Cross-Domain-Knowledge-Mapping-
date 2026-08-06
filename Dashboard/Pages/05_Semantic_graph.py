import streamlit as st
import os

st.markdown(
    "<h2 style='color:#3b82f6;'>Semantic Knowledge Graph 🌐</h2>",
    unsafe_allow_html=True,
)

st.write(
    "This page displays the interactive semantic graph built from the "
    "extracted industry–AI tool relations."
)
df = st.session_state.get("df", None)

if df is None:
    st.warning(
        "No dataset uploaded. Please upload a CSV on the Upload page to generate the semantic graph."
    )
else:
    html_path = os.path.join(os.path.dirname(__file__), "..", "knowledge_graph.html")
    html_path = os.path.abspath(html_path)

    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            html_content = f.read()
        # Use iframe with srcdoc to embed the HTML content (replacement for deprecated components.v1.html)
        st.iframe(srcdoc=html_content, height=800, scrolling=True)
    else:
        st.error(
            "knowledge_graph.html not found. "
            "Please run graph_builder.py to generate the latest semantic graph."
        )
