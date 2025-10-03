import networkx as nx
import matplotlib.pyplot as plt
import community as community_louvain

# Create synthetic graph
G = nx.karate_club_graph()

# Define resolution values to test
resolutions = [0.5, 1.0, 1.5]

#Prepare plots
fig, axes = plt.subplots(1, len(resolutions), figsize=(18,6))

# Apply Louvain method with different resolution parameters
for i, resolution in enumerate(resolutions):
    # Compute partition
    partition = community_louvain.best_partition(G, resolution=resolution)
    modularity = community_louvain.modularity(partition, G)
    
    # Assingn colors to communities
    communities = set(partition.values())
    color_map = {community: idx for idx, community in enumerate(communities)}
    node_colors = [color_map[partition[node]] for node in G.nodes()]
    
    # Draw graph
    pos = nx.spring_layout(G, seed=42)
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, cmap=plt.cm.Set3, 
                           ax=axes[i], node_size=100)
    nx.draw_networkx_edges(G, pos, ax=axes[i], alpha=0.5)
    axes[i].set_title(f"Resolution = {resolution}\nModularity = {modularity: .4f}")
    axes[i].axis('off')
    
plt.tight_layout()
plt.show()
    
    
    