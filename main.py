import networkx as nx
import matplotlib.pyplot as plt

from graph_data import build_graph
from pathfinding import bfs_iterative, dfs_iterative, dijkstra, get_shortest_path


def summarize_graph(graph):
    nodes = graph.number_of_nodes()
    edges = graph.number_of_edges()
    weights = [data["weight"] for _, _, data in graph.edges(data=True)]
    min_w = min(weights) if weights else 0
    max_w = max(weights) if weights else 0
    avg_w = round(sum(weights) / len(weights), 2) if weights else 0
    print(f"Nodes: {nodes} | Edges: {edges}")
    print(f"Edge weights: min={min_w}, max={max_w}, avg={avg_w}")
    top_edges = sorted(
        ((u, v, data["weight"]) for u, v, data in graph.edges(data=True)),
        key=lambda e: e[2],
        reverse=True,
    )
    if top_edges:
        print("Top connections by weight:")
        for u, v, w in top_edges[:5]:
            print(f"  {u} - {v}: {w}")


map_graph, positions = build_graph()
summarize_graph(map_graph)

start = "Valentine"

print(f"DFS traversal from {start}: ", end="")
dfs_order = dfs_iterative(map_graph, start)
print()
print(f"DFS visited set: {dfs_order}")

print(f"BFS traversal from {start}: ", end="")
bfs_order = bfs_iterative(map_graph, start)
print()
print(f"BFS visited set: {bfs_order}")

print("\n" + "="*60)
print("Dijkstra's Algorithm - Shortest Paths")
print("="*60)

distances, previous = dijkstra(map_graph, start)

print(f"\nShortest distances from {start}:")
for vertex in sorted(distances.keys()):
    dist = distances[vertex]
    if dist == float('infinity'):
        print(f"  {vertex}: unreachable")
    else:
        print(f"  {vertex}: {dist}")

print(f"\nShortest paths from {start}:")
for vertex in sorted(map_graph.nodes()):
    if vertex != start:
        path = get_shortest_path(previous, start, vertex)
        if path:
            path_str = " -> ".join(path)
            print(f"  {start} to {vertex}: {path_str} (distance: {distances[vertex]})")
        else:
            print(f"  {start} to {vertex}: No path found")

weights = nx.get_edge_attributes(map_graph, "weight")

nx.draw(
    map_graph,
    positions,
    with_labels=True,
    node_size=800,
    node_color="#cfe2f3",
    font_size=8,
    font_weight="bold",
)
nx.draw_networkx_edge_labels(
    map_graph,
    positions,
    edge_labels=weights,
    font_size=7,
)

plt.show()
