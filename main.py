import networkx as nx
from collections import deque
import matplotlib.pyplot as plt
from nodes import RED_LINE, BLUE_LINE, GREEN_LINE, EDGES, pos
from dfs import dfs
from bfs import bfs
from dijkstra import dijkstra


def main():
    nodes = RED_LINE + BLUE_LINE + GREEN_LINE

    G = nx.Graph()
    G.add_nodes_from(nodes)
    G.add_edges_from(EDGES)

    # TASK 1
    # plt.figure(figsize=(12, 6))
    # nx.draw(G, pos, with_labels=True, node_size=700, font_size=8, width=1.5)
    # plt.show()
    # TASK 2
    # print(dfs(G, "Звіринецька", "Олімпійська"))
    # print(bfs(G, deque(["Звіринецька"]), "Олімпійська"))
    # print(nx.shortest_path(G, "Звіринецька", "Олімпійська"))
    # TASK 3
    print(dijkstra(G, "Звіринецька", "Олімпійська"))


if __name__ == "__main__":
    main()
