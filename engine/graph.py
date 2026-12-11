import math


class LocationNode:

    def __init__(self, node_id: str, name: str, category: str, x: float, y: float):
        self.id = node_id
        self.name = name
        self.category = category
        self.x = x
        self.y = y

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "x": self.x,
            "y": self.y,
        }

class PathEdge:

    def __init__(self, source: str, target: str, distance: float, is_covered: bool = False):
        self.source = source
        self.target = target
        self.distance = distance
        self.is_covered = is_covered

    def get_effective_cost(self, rainy_mode: bool = False, blocked_edges: set = None) -> float:
    
        if blocked_edges and (self.source, self.target) in blocked_edges:
            return float("inf")

        if rainy_mode and not self.is_covered:
            return self.distance * 2.5

        return self.distance

    def to_dict(self) -> dict:
        return {
            "source": self.source,
            "target": self.target,
            "distance": self.distance,
            "is_covered": self.is_covered,
        }


class CampusGraph:

    def __init__(self):
        self.nodes: dict[str, LocationNode] = {}
        self.adjacency_list: dict[str, list[PathEdge]] = {}

    def add_node(self, node: LocationNode) -> None:
        self.nodes[node.id] = node
        if node.id not in self.adjacency_list:
            self.adjacency_list[node.id] = []

    def add_undirected_edge(
        self, id1: str, id2: str, distance: float, is_covered: bool = False
    ) -> None:
        if id1 not in self.nodes or id2 not in self.nodes:
            raise ValueError(f"Both nodes ({id1}, {id2}) must exist before adding an edge.")

        self.adjacency_list[id1].append(PathEdge(id1, id2, distance, is_covered))
        self.adjacency_list[id2].append(PathEdge(id2, id1, distance, is_covered))

    def get_neighbors(self, node_id: str) -> list[PathEdge]:
        return self.adjacency_list.get(node_id, [])

    def euclidean_distance(self, id1: str, id2: str) -> float:
        n1, n2 = self.nodes[id1], self.nodes[id2]
        return math.hypot(n2.x - n1.x, n2.y - n1.y)