import pandas as pd
import networkx as nx
from pyvis.network import Network

# 1. Load data
triples = pd.read_csv("Data/processed/Relations_extracted.csv")
print("Columns:", triples.columns)

# 2. Clean column names and data
triples.columns = triples.columns.str.strip()
triples = triples.fillna('Unknown')

# Optionally sample a subset to keep the graph clear when developing:
# triples = triples.sample(n=100, random_state=42)  # Remove this line for full data

# 3. Build Graph – use concise labels, tooltips for details
G = nx.DiGraph()

for _, row in triples.iterrows():
    subj = str(row["Industry"]).strip()
    obj = str(row["AI_tool"]).strip()
    rel = str(row["relations"]).strip()

    # Use tooltip titles, not always-on labels, to reduce clutter
    G.add_node(subj, title=f"Industry: {subj}")
    G.add_node(obj, title=f"AI_tool: {obj}")
    G.add_edge(subj, obj, label=rel, title=rel)

print(f"✅ Graph built with {len(G.nodes())} nodes and {len(G.edges())} edges.")

# 4. Visualize with PyVis – tune layout, reduce overlapping labels
net = Network(height="700px", width="100%", directed=True, bgcolor="#222222", font_color="white")
net.from_nx(G)

# Physics/repulsion helps avoid overlaps
net.barnes_hut(gravity=-30000, central_gravity=0.2, spring_length=150, spring_strength=0.04)

# Only show a label on hover–for ALL nodes, remove always-on labels to declutter:
for node in net.nodes:
    node["label"] = ""  # Comment out for always-on labels

# Optional: Emphasize most-connected nodes by sizing
degrees = dict(G.degree())
for node in net.nodes:
    node['value'] = degrees[node['id']]

# 5. Save and display the network
net.show("knowledge_graph.html", notebook=False)
print("🌐 Graph saved as knowledge_graph.html — open it in your browser!")

# 6. Print node names if you wish to inspect them:
print("Sample nodes:", list(G.nodes)[:20])
