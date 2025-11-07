import pandas as pd
import spacy
import os

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Load dataset
data = pd.read_csv("Data/Raw/ai_adoption_small.csv")

# Function to extract relations from a sentence
def extract_relations(text):
    doc = nlp(text)
    triples = []

    for sent in doc.sents:
        subject = None
        relation = None
        object_ = None

        for token in sent:
            if "subj" in token.dep_:
                subject = token.text
            if token.pos_ == "VERB":
                relation = token.lemma_  # base form
            if "obj" in token.dep_:
                object_ = token.text

        if subject and relation and object_:
            triples.append((subject, relation, object_))

    return triples


data["relations"] = data["User_Feedback"].apply(extract_relations) # Apply relation extraction to each sentence

# Display sample
print(data.head())

# Ensure output folder exists
os.makedirs("data/processed", exist_ok=True)

# Save processed data
output_path = "data/processed/Relations_extracted.csv"
data.to_csv(output_path, index=False)
print(f"Relations saved to {output_path}")
