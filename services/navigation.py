import networkx as nx
from utils.loader import load_json


def get_route(start, destination):
    stadium = load_json("stadium.json")

    graph = nx.Graph()

    for edge in stadium["edges"]:
        graph.add_edge(
            edge["from"],
            edge["to"],
            weight=edge["distance"]
        )

    try:
        path = nx.shortest_path(graph, start, destination, weight="weight")
        distance = nx.shortest_path_length(graph, start, destination, weight="weight")

        return {
            "path": path,
            "distance": distance,
            "time": round(distance / 70)
        }

    except:
        return None