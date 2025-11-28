import streamlit as st
st.markdown("<h2 style='color:#3b5bdb;'>Data Overview Portal 📈</h2>", unsafe_allow_html=True)
df = st.session_state.get("df", None)
if df is not None:
    st.success(f"Dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
    st.write("**Column Statistics**")
    st.write(df.describe(include='all'))
    st.write("**Column Types**")
    st.write(df.dtypes)
    st.write("**Missing Values per Column**")
    st.write(df.isnull().sum())
    st.write("**First 10 Rows Sample**")
    st.dataframe(df.head(10))
else:
    st.warning("No dataset found. Please upload a CSV in the Upload page first.")
