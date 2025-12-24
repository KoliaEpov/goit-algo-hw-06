import networkx as nx
import matplotlib.pyplot as plt
from nodes import RED_LINE, BLUE_LINE, GREEN_LINE, blue_edges, green_edges, red_edges, transfer_edges


nodes = RED_LINE + BLUE_LINE + GREEN_LINE

G = nx.Graph()
G.add_nodes_from(nodes)
G.add_edges_from(blue_edges)
G.add_edges_from(red_edges)
G.add_edges_from(green_edges)
G.add_edges_from(transfer_edges)

print(G.nodes())

pos = nx.spring_layout(G, scale=0.5)
nx.draw(G, with_labels=True)
plt.show()
