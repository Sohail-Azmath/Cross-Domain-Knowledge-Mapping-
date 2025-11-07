import pandas as pd
from sentence_transformers import SentenceTransformer, util

# Load your processed relations CSV
triples = pd.read_csv("Data/processed/Relations_extracted.csv")

# Ensure no missing feedback text for semantic search
sentences = triples["User_Feedback"].dropna().astype(str).str.strip().tolist()

# Load the model (can use any available model)
model = SentenceTransformer('all-MiniLM-L6-v2')

# Encode all feedback sentences
embeddings = model.encode(sentences, convert_to_tensor=True)

# Example query – you can use any user input here
query = "What is related to AI adoption in technology?"

query_embedding = model.encode(query, convert_to_tensor=True)

# Compute cosine similarity against all feedback sentences
cosine_scores = util.cos_sim(query_embedding, embeddings).cpu().numpy()[0]

# Get top N results (highest score, most similar)
top_n = 10
top_indices = cosine_scores.argsort()[-top_n:][::-1]

print("\nTop matches for query '{}':\n".format(query))
for i in top_indices:
    print(f"{sentences[i]} --> Score: {cosine_scores[i]:.3f}")

    # Optionally, display metadata from the CSV for context:
    row = triples.iloc[i]
    print(f"  Industry: {row['Industry']}, AI Tool: {row['AI_tool']}, Country: {row['Country']}\n")
