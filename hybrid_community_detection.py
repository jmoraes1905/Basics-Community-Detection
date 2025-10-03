# -*- coding: utf-8 -*-
"""
Created on Fri Oct  3 10:25:08 2025

@author: Joel Godoy
"""

import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from node2vec import Node2Vec 

# Create a graph with node attributes -- I confess, I had AI create this one. Totally not worth it

G = nx.Graph()
nodes = {
    1: {'age':25, 'activity':7},
    2: {'age':30, 'activity':6},
    3: {'age':22, 'activity':8},
    4: {'age':45, 'activity':3},
    5: {'age':50, 'activity':2},
    6: {'age':47, 'activity':4},
    7: {'age':35, 'activity':5},
    8: {'age':33, 'activity':6},
    9: {'age':36, 'activity':5}
}

for node, attrs in nodes.items():
    G.add_node(node, **attrs)
    
edges = [
    (1,2), (1,3), (2,3),
    (4,5), (4,6), (5,6),
    (7,8), (7,9), (8,9),
    (3,7), (6,9)
]

G.add_edges_from(edges)

# Compute Node2Vec embedding -- this method of embedding is likel the best for community detection
node2vec = Node2Vec(G, dimensions=4, walk_length=10, num_walks=50, workers=1, seed=42)
model = node2vec.fit(window=5, min_count=1)

# Combine embeddings with node attributes
features = []
for node in G.nodes():
    emb = model.wv[str(node)]
    age = G.nodes[node]['age']
    activity = G.nodes[node]['activity']
    combined = np.concatenate((emb, [age, activity]))
    features.append(combined)
    
# Normalize and cluster
scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

kmeans = KMeans(n_clusters=3, random_state=42)
labels= kmeans.fit_predict(features_scaled)

# Assign labels and visualize
for node, label in zip(G.nodes(), labels):
    G.nodes[node]['hybrid_community'] = label
    
pos = nx.spring_layout(G, seed=42)
colors = [G.nodes[n]['hybrid_community'] for n in G.nodes()]
nx.draw(G, pos, with_labels=True, node_color=colors, cmap=plt.cm.Set2, node_size=500)
plt.title("Hybrid Community Detection (Structure + Attributes)")
plt.show()
