import streamlit as st
import pandas as pd

st.markdown("<h2 style='color:#4e4376;'>Upload Your Dataset 📂</h2>", unsafe_allow_html=True)
uploaded_file = st.file_uploader("Upload your CSV file", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.session_state["df"] = df
    st.success("Upload successful! Preview below 👇")
    st.dataframe(df, use_container_width=True)
    st.write(f"Rows: {len(df)}, Columns: {len(df.columns)}")
    st.balloons()
else:
    st.info("Please upload a CSV to proceed.")
