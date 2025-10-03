# -*- coding: utf-8 -*-
"""
Created on Fri Oct  3 10:49:49 2025

@author: Joel Godoy
"""

import networkx as nx
import matplotlib.pyplot as plt
import community as community_louvain

# Create a sample graph -- Look guys, I'm gonna let AI do that, I'm not the most creative in this matter
G = nx.Graph()

edges = [
    ('Alice', 'Bob'), ('Alice', 'Charlie'), ('Bob','Charlie'),
    ('Charlie','Diana'), ('Diana', 'Eve'), ('Eve','Frank'),
    ('Frank', 'Diana'), ('Alice', 'Eve'), ('Bob', 'Frank'),
    ('George', 'Helen'), ('Helen','Ian'), ('Ian','George'),
    ('George','Alice'),('Helen','Charlie')
]
G.add_edges_from(edges)

# Apply Louvain method
partition = community_louvain.best_partition(G)

# Assign colors to communities
communities = set(partition.values())
color_map = {community: idx for idx, community in enumerate(communities)}
node_colors = [color_map[partition[node]] for node in G.nodes()]

# Visualization
pos = nx.spring_layout(G, seed=42)
plt.figure(figsize=(8,6))
nx.draw_networkx_nodes(G, pos, node_color=node_colors, cmap=plt.cm.Set3, node_size=500)
nx.draw_networkx_edges(G, pos, alpha=0.5)
nx.draw_networkx_labels(G, pos, font_size=10)
plt.title("Community Detection with Louvain Algorithm")
plt.axis('off')
plt.tight_layout()
plt.show()