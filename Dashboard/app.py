# import streamlit as st
# import pandas as pd
# from sentence_transformers import SentenceTransformer, util
# import matplotlib.pyplot as plt

# # --- Upload dataset ---
# st.title('Semantic Search & Data Visualization Dashboard')
# uploaded_file = st.file_uploader("Choose a CSV file", type='csv')
# if uploaded_file:
#     df = pd.read_csv(uploaded_file)
#     st.subheader("Preview Dataset")
#     st.dataframe(df)

#     # Example: use a column that contains text for semantic search
#     text_column = st.selectbox("Text column to search:", df.columns)

#     # --- Semantic Search ---
#     st.header('Semantic Search')
#     user_query = st.text_input('Enter your semantic search query:')
#     if 'model' not in st.session_state:
#         st.session_state.model = SentenceTransformer('all-MiniLM-L6-v2')

#     if st.button('Search') and user_query:
#         sentences = df[text_column].dropna().astype(str).tolist()
#         embeddings = st.session_state.model.encode(sentences, convert_to_tensor=True)
#         query_embedding = st.session_state.model.encode(user_query, convert_to_tensor=True)
#         cosine_scores = util.cos_sim(query_embedding, embeddings)[0].cpu().numpy()
#         top_n = 10
#         top_indices = cosine_scores.argsort()[-top_n:][::-1]

#         st.subheader("Top Matches")
#         for idx in top_indices:
#             st.write(f"{sentences[idx]} (Score: {cosine_scores[idx]:.3f})")

#     # --- Visualization ---
#     st.header('Visualization')
#     chart_type = st.selectbox("Select chart type", ['Bar', 'Line', 'Scatter', 'Histogram'])
#     x_axis = st.selectbox("X axis", df.columns)
#     y_axis = st.selectbox("Y axis", df.columns)

#     if st.button('Draw chart'):
#         if chart_type == 'Bar':
#             fig, ax = plt.subplots()
#             df.groupby(x_axis)[y_axis].mean().plot(kind='bar', ax=ax)
#             st.pyplot(fig)
#         elif chart_type == 'Line':
#             fig, ax = plt.subplots()
#             df.plot(x=x_axis, y=y_axis, kind='line', ax=ax)
#             st.pyplot(fig)
#         elif chart_type == 'Scatter':``
#             fig, ax = plt.subplots()
#             df.plot.scatter(x=x_axis, y=y_axis, ax=ax)
#             st.pyplot(fig)
#         elif chart_type == 'Histogram':
#             fig, ax = plt.subplots()
#             df[y_axis].plot(kind='hist', ax=ax, bins=30)
#             st.pyplot(fig)

# import streamlit as st
# import pandas as pd
# from sentence_transformers import SentenceTransformer, util
# import plotly.express as px

# # --- Title & style ---
# st.markdown(
#     """
#     <div style='background: linear-gradient(to right, #2b5876, #4e4376); padding: 1.5rem; border-radius:10px;'>
#         <h1 style='color:#fff; text-align:center;'>🔍 Semantic Search & Data Visualization Dashboard 🌈</h1>
#     </div>
#     """,
#     unsafe_allow_html=True
# )
# st.write("---")

# # --- Upload dataset ---
# st.markdown(
#     "<h3 style='color:#4e4376;'>Step 1️⃣: Upload Your Dataset</h3>",
#     unsafe_allow_html=True,
# )
# uploaded_file = st.file_uploader("Upload a CSV file", type="csv")
# if uploaded_file is not None:
#     df = pd.read_csv(uploaded_file)
#     st.success("Dataset uploaded successfully! 👏")
#     st.dataframe(df, use_container_width=True)

#     # --- Semantic Search ---
#     st.write("---")
#     st.markdown("<h3 style='color:#9467bd;'>Step 2️⃣: Semantic Search</h3>", unsafe_allow_html=True)
#     text_column = st.selectbox("📝 Choose the column for text search:", df.columns)
#     user_query = st.text_input("🔎 Enter your semantic search query:")

#     if 'model' not in st.session_state:
#         st.session_state.model = SentenceTransformer("all-MiniLM-L6-v2")

#     search_btn = st.button("💡 Perform Semantic Search")
#     if search_btn and user_query:
#         sentences = df[text_column].dropna().astype(str).tolist()
#         embeddings = st.session_state.model.encode(sentences, convert_to_tensor=True)
#         query_embedding = st.session_state.model.encode(user_query, convert_to_tensor=True)
#         cosine_scores = util.cos_sim(query_embedding, embeddings)[0].cpu().numpy()
#         top_n = min(10, len(sentences))
#         top_indices = cosine_scores.argsort()[-top_n:][::-1]

#         st.success("Top semantic matches:")
#         for idx in top_indices:
#             st.markdown(
#                 f"<div style='background: #e6f2ff; border-radius:6px; padding: 0.5rem; margin-bottom: 0.2rem;'><strong>{sentences[idx]}</strong> <span style='color:#48cae4;'>(Score: {cosine_scores[idx]:.3f})</span></div>",
#                 unsafe_allow_html=True,
#             )

#     # --- Visualization ---
#     st.write("---")
#     st.markdown("<h3 style='color:#43aa8b;'>Step 3️⃣: Visualize Data</h3>", unsafe_allow_html=True)
#     chart_type = st.selectbox("📊 Choose chart type:", ["Bar", "Line", "Scatter", "Histogram"])
#     x_axis = st.selectbox("X axis", df.columns)
#     y_axis = st.selectbox("Y axis", df.columns)

#     if st.button("🎨 Draw Chart"):
#         if chart_type == "Bar":
#             fig = px.bar(df, x=x_axis, y=y_axis, color=x_axis, template="plotly", title="Bar Chart")
#             st.plotly_chart(fig, use_container_width=True)
#         elif chart_type == "Line":
#             fig = px.line(df, x=x_axis, y=y_axis, color=x_axis, template="plotly", title="Line Chart")
#             st.plotly_chart(fig, use_container_width=True)
#         elif chart_type == "Scatter":
#             fig = px.scatter(df, x=x_axis, y=y_axis, color=x_axis, template="plotly", title="Scatter Chart")
#             st.plotly_chart(fig, use_container_width=True)
#         elif chart_type == "Histogram":
#             fig = px.histogram(df, x=y_axis, nbins=30, template="plotly", title="Histogram")
#             st.plotly_chart(fig, use_container_width=True)

#     st.info("✨ Pro tip: To further customize colors and styles, use sidebar options or advanced Plotly/Altair settings!")

# else:
#     st.warning("👆 Please upload a CSV file to begin.")

# st.markdown("---")
# st.markdown(
#     "<div style='text-align:center; color:#bbb;'>Powered by <strong>Streamlit</strong> 🚀 | Designed with ❤️ for data clarity and vibrance.</div>",
#     unsafe_allow_html=True,
# )

# import streamlit as st

# st.set_page_config(page_title="🚀 Data Dashboard Portal", layout="wide")

# st.markdown(
#     """
#     <div style='background: linear-gradient(to right, #4e4376, #2b5876); padding: 1.5rem; border-radius:10px;'>
#         <h1 style='color:#fff; text-align:center;'>🚀 Data Dashboard Portal</h1>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# # st.write("Welcome! Use the sidebar to navigate between Upload, Semantic Search, Visualization, Data Overview, and Admin Portal.")
# st.markdown(
#     """
#     <h3 style='text-align:center; font-weight:bold; color:#ffffff;'>
#         Welcome! Use the sidebar to navigate between Upload, Semantic Search, Visualization, Data Overview, and Admin Portal.
#     </h3>
#     """,
#     unsafe_allow_html=True,
# )
# st.markdown("---")
# st.markdown(
#     "<div style='text-align:center; color:#bbb;'>Powered by <strong>Streamlit</strong> 🌈</div>",
#     unsafe_allow_html=True,
# )

import streamlit as st

st.set_page_config(page_title="🚀 Data Dashboard Portal", layout="wide")

st.markdown(
    """
    <div style='background: linear-gradient(to right, #4e4376, #2b5876); padding: 1.5rem; border-radius:10px;'>
        <h1 style='color:#fff; text-align:center;'>🚀 Data Dashboard Portal</h1>
    </div>
    """,
    unsafe_allow_html=True,
)

# Top spacer
st.markdown("<div style='height:8vh;'></div>", unsafe_allow_html=True)

# Centered welcome text (title)
st.markdown(
    """
    <h2 style='text-align:center; font-weight:bold;'>
        Welcome to the Cross Domain Knowledge Mapping
    </h2>
    """,
    unsafe_allow_html=True,
)

# st.markdown(
#     """
#     <p style='text-align:center; max-width:900px; margin-left:auto; margin-right:auto;'>
#     This dashboard supports <b>Cross Domain Knowledge Mapping</b> by combining relation extraction,
#     semantic search, and interactive visualizations. Upload your AI adoption dataset to explore
#     industry–tool relationships, search feedback semantically, and view rich summaries and charts
#     through dedicated user and admin portals.
#     </p>
#     """,
#     unsafe_allow_html=True,
# )
# st.markdown(
#     """
#     <p style='text-align:center; max-width:900px; margin: 1.5rem auto 0 auto;
#               font-size:1.15rem; line-height:1.6;'>
#         This project provides a unified <b>Cross Domain Knowledge Mapping</b> interface for AI adoption data.
#         It extracts relationships from text, builds an interactive knowledge graph, and enables
#         <b>semantic search</b> and <b>rich visual analytics</b> through dedicated user, overview, and admin portals.
#     </p>
#     """,
#     unsafe_allow_html=True,
# )
st.markdown(
    """
    <p style='text-align:justify; max-width:900px; margin: 1.5rem auto 0 auto;
              font-size:1.15rem; line-height:1.6;'>
        This project provides a unified <b>Cross Domain Knowledge Mapping</b> interface for AI adoption data.
        It extracts relationships from text, builds an interactive knowledge graph, and enables
        <b>semantic search</b> and <b>rich visual analytics</b> through dedicated user, overview, and admin portals.
    </p>
    """,
    unsafe_allow_html=True,
)




# Small spacer
st.markdown("<div style='height:2vh;'></div>", unsafe_allow_html=True)

# Centered instructions text
st.markdown(
    """
    <p style='text-align:center; font-size:1.1rem;'>
        Use the sidebar to navigate between Upload, Semantic Search, Visualization, Data Overview, and Admin Portal.
    </p>
    """,
    unsafe_allow_html=True,
)

# Big spacer to push footer down
st.markdown("<div style='height:40vh;'></div>", unsafe_allow_html=True)

# Footer at bottom
st.markdown(
    "<div style='text-align:center; color:#bbb;'>Powered by <strong>Streamlit</strong> 🌈</div>",
    unsafe_allow_html=True,
)
