import pandas as pd
import spacy
 
nlp = spacy.load("en_core_web_sm")
 
# Load dataset
data = pd.read_csv("Data/Raw/ai_adoption_small.csv")
 
def extract_entities(text):
    doc = nlp(text)
    return [(ent.text, ent.label_) for ent in doc.ents]
 
# Apply NER to each sentence
data["entities"] = data["Daily_Active_Users"].astype(str).apply(extract_entities)
 
# Display sample
print(data.head())
 
# Save processed data
data.to_csv("data/processed/Entities_extracted.csv", index=False)
print("Entities saved to data/processed/entities_extracted.csv")
 
 