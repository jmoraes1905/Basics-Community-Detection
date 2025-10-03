import networkx as nx
import matplotlib.pyplot as plt
import community as community_louvain

# Create a small synthetic graph
G= nx.karate_club_graph()

# Store modularity scores and partitions
modularity_scores = []
partitions = []
graphs = [G]

# Perform Louvain iterations manualy to simulate hierarchical levels -- it`s worth to know that Louvain would stop at first level if let alone in this case
for level in range(3): #simulate up to 3 hierarchical levels
    
    
    current_graph = graphs[-1]
    partition = community_louvain.best_partition(current_graph)
    modularity = community_louvain.modularity(partition, current_graph)
   
    modularity_scores.append(modularity)
    partitions.append(partition)

    print(f"Level {level}: {current_graph.number_of_nodes()} nodes, {current_graph.number_of_edges()} edges")
    #Aggregate communities into super-nodes
    community_graph = nx.Graph()
    for node in current_graph.nodes():
        community_graph.add_nodes_from(set(partition.values()))

    for u, v in current_graph.edges():
        cu = partition[u]
        cv = partition[v]
        if community_graph.has_edge(cu, cv):
            community_graph[cu][cv]['weight'] += 1
        else:
            community_graph.add_edge(cu, cv, weight=1)
                
    graphs.append(community_graph)
    
#Plot each hierarchical level
if partitions:
    fig, axes = plt.subplots(1, len(partitions),figsize=(15,5))
    for i, (graph, partition, modularity) in enumerate(zip(graphs[:-1], partitions, modularity_scores)):
        pos= nx.spring_layout(graph, seed=42)
        communities = set(partition.values())
        color_map= {community: idx for idx, community in enumerate(communities)}
        node_colors = [color_map[partition[node]] for node in graph.nodes()]
        
        nx.draw_networkx_nodes(graph, pos, node_color=node_colors, cmap=plt.cm.Set3, ax=axes[i], node_size=100)
        nx.draw_networkx_edges(graph, pos, ax=axes[i], alpha=0.5)
        axes[i].set_title(f"Level {i+1}\nModularity: {modularity: .4f}")
        axes[i].axis('off')
        
    plt.tight_layout()
    plt.show()
else:
    print("No partitions were computed. Skipping plot.")