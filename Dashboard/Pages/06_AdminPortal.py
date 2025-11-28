import streamlit as st
import pandas as pd

st.markdown("<h2 style='color:#d7263d;'>Admin Portal 🛡️</h2>", unsafe_allow_html=True)
df = st.session_state.get("df", None)
st.info("This portal lets you control data access and resets. (Expand with authentication as needed!)")
if df is not None:
    st.write("Full dataset preview:")
    st.dataframe(df)
    if st.button("🔄 Reset Data"):
        st.session_state.pop("df")
        st.warning("Dataset reset. Please upload a new CSV on the Upload page.")
    example_users = ["User1", "User2", "User3"]
    st.write("User Management Demo:")
    selected_user = st.selectbox("Select user to manage:", example_users)
    st.button("Deactivate User (demo)")
    st.success("Expand with real data and controls as needed!")
else:
    st.warning("No dataset found to administer.")
