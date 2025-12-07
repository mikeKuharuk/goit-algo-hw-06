import networkx as nx


def build_graph():
    graph = nx.Graph()

    towns = [
        "Valentine",
        "Rhodes",
        "Saint Denis",
        "Strawberry",
        "Blackwater",
        "Tumbleweed",
        "Annesburg",
        "Armadillo",
        "Van Horn",
    ]

    base_edges = [
        ("Valentine", "Strawberry", 25),
        ("Valentine", "Rhodes", 55),
        ("Valentine", "Saint Denis", 70),
        ("Valentine", "Blackwater", 60),
        ("Valentine", "Annesburg", 80),
        ("Rhodes", "Saint Denis", 20),
        ("Rhodes", "Blackwater", 70),
        ("Rhodes", "Van Horn", 55),
        ("Saint Denis", "Van Horn", 45),
        ("Saint Denis", "Annesburg", 65),
        ("Annesburg", "Van Horn", 15),
        ("Blackwater", "Strawberry", 25),
        ("Blackwater", "Armadillo", 70),
        ("Blackwater", "Tumbleweed", 85),
        ("Armadillo", "Tumbleweed", 25),
        ("Armadillo", "Rhodes", 110),
        ("Tumbleweed", "Saint Denis", 150),
    ]

    max_base = max(d for _, _, d in base_edges)
    scale = 10 / max_base if max_base else 1

    graph.add_nodes_from(towns)
    for u, v, d in base_edges:
        graph.add_edge(u, v, weight=round(d * scale, 2))

    positions = {
        "Tumbleweed": (-90, -20),
        "Armadillo": (-75, -10),
        "Blackwater": (-40, 0),
        "Strawberry": (-50, 20),
        "Valentine": (-30, 40),
        "Rhodes": (20, 10),
        "Saint Denis": (35, -5),
        "Van Horn": (60, 25),
        "Annesburg": (70, 50),
    }

    return graph, positions

