import streamlit as st
import plotly.express as px

st.markdown("<h2 style='color:#43aa8b;'>Visualize Data 📊</h2>", unsafe_allow_html=True)
df = st.session_state.get("df", None)
if df is not None:
    chart_type = st.selectbox("Chart type:", ["Bar", "Line", "Scatter", "Histogram"])
    x_axis = st.selectbox("X axis", df.columns)
    y_axis = st.selectbox("Y axis", df.columns)

    if st.button("Draw Chart"):
        if chart_type == "Bar":
            fig = px.bar(df, x=x_axis, y=y_axis, color=x_axis, template="plotly_dark", title="Bar Chart")
            st.plotly_chart(fig, use_container_width=True)
        elif chart_type == "Line":
            fig = px.line(df, x=x_axis, y=y_axis, color=x_axis, template="plotly_dark", title="Line Chart")
            st.plotly_chart(fig, use_container_width=True)
        elif chart_type == "Scatter":
            fig = px.scatter(df, x=x_axis, y=y_axis, color=x_axis, template="plotly_dark", title="Scatter Chart")
            st.plotly_chart(fig, use_container_width=True)
        elif chart_type == "Histogram":
            fig = px.histogram(df, x=y_axis, nbins=30, template="plotly_dark", title="Histogram")
            st.plotly_chart(fig, use_container_width=True)

    st.info("Tip: Change axes and chart types for different views!")
else:
    st.warning("No dataset found. Please upload a CSV in the Upload page first.")
