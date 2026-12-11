import heapq
import time
from collections import deque
from engine.graph import CampusGraph


class Pathfinder:

    def __init__(self, graph: CampusGraph):
        self.graph = graph

    def _build_blocked_set(self, blocked_paths: list[list[str]]) -> set[tuple[str, str]]:
        blocked = set()
        for pair in blocked_paths or []:
            if len(pair) == 2:
                blocked.add((pair[0], pair[1]))
                blocked.add((pair[1], pair[0]))
        return blocked

    def _reconstruct_path(self, came_from: dict[str, str | None], start: str, goal: str) -> list[str]:
        if goal not in came_from:
            return []
        path = []
        current = goal
        while current is not None:
            path.append(current)
            current = came_from[current]
        path.reverse()
        return path if path and path[0] == start else []

    def _calculate_real_distance(self, path: list[str]) -> float:
        total = 0.0
        for i in range(len(path) - 1):
            for edge in self.graph.get_neighbors(path[i]):
                if edge.target == path[i + 1]:
                    total += edge.distance
                    break
        return round(total, 1)

    def bfs(self, start: str, goal: str, blocked_paths: list[list[str]] = None) -> dict:
        t0 = time.perf_counter()
        blocked = self._build_blocked_set(blocked_paths)

        queue = deque([start])
        came_from: dict[str, str | None] = {start: None}
        visited_order: list[str] = []

        while queue:
            current = queue.popleft()
            visited_order.append(current)

            if current == goal:
                break

            for edge in self.graph.get_neighbors(current):
                if (edge.source, edge.target) in blocked:
                    continue
                if edge.target not in came_from:
                    came_from[edge.target] = current
                    queue.append(edge.target)

        path = self._reconstruct_path(came_from, start, goal)
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)

        return {
            "algorithm": "BFS (Fewest Hops)",
            "found": len(path) > 0,
            "path": path,
            "visited_order": visited_order,
            "nodes_explored": len(visited_order),
            "total_distance": self._calculate_real_distance(path),
            "effective_cost": self._calculate_real_distance(path),
            "execution_time_ms": elapsed_ms,
        }

    def dijkstra(
        self, start: str, goal: str, rainy_mode: bool = False, blocked_paths: list[list[str]] = None
    ) -> dict:
        t0 = time.perf_counter()
        blocked = self._build_blocked_set(blocked_paths)

        pq: list[tuple[float, str]] = [(0.0, start)]
        best_cost: dict[str, float] = {start: 0.0}
        came_from: dict[str, str | None] = {start: None}
        visited_order: list[str] = []
        settled: set[str] = set()

        while pq:
            current_cost, current = heapq.heappop(pq)

            if current in settled:
                continue
            settled.add(current)
            visited_order.append(current)

            if current == goal:
                break

            for edge in self.graph.get_neighbors(current):
                step_cost = edge.get_effective_cost(rainy_mode=rainy_mode, blocked_edges=blocked)
                if step_cost == float("inf"):
                    continue

                new_cost = current_cost + step_cost
                if new_cost < best_cost.get(edge.target, float("inf")):
                    best_cost[edge.target] = new_cost
                    came_from[edge.target] = current
                    heapq.heappush(pq, (new_cost, edge.target))

        path = self._reconstruct_path(came_from, start, goal)
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)

        return {
            "algorithm": "Dijkstra's Algorithm",
            "found": len(path) > 0,
            "path": path,
            "visited_order": visited_order,
            "nodes_explored": len(visited_order),
            "total_distance": self._calculate_real_distance(path),
            "effective_cost": round(best_cost.get(goal, 0.0), 1) if path else 0.0,
            "execution_time_ms": elapsed_ms,
        }

    def astar(
        self, start: str, goal: str, rainy_mode: bool = False, blocked_paths: list[list[str]] = None
    ) -> dict:
        t0 = time.perf_counter()
        blocked = self._build_blocked_set(blocked_paths)

        start_h = self.graph.euclidean_distance(start, goal)
        pq: list[tuple[float, float, str]] = [(start_h, 0.0, start)]
        g_score: dict[str, float] = {start: 0.0}
        came_from: dict[str, str | None] = {start: None}
        visited_order: list[str] = []
        settled: set[str] = set()

        while pq:
            _, current_g, current = heapq.heappop(pq)

            if current in settled:
                continue
            settled.add(current)
            visited_order.append(current)

            if current == goal:
                break

            for edge in self.graph.get_neighbors(current):
                step_cost = edge.get_effective_cost(rainy_mode=rainy_mode, blocked_edges=blocked)
                if step_cost == float("inf"):
                    continue

                tentative_g = current_g + step_cost
                if tentative_g < g_score.get(edge.target, float("inf")):
                    g_score[edge.target] = tentative_g
                    came_from[edge.target] = current
                    f_score = tentative_g + self.graph.euclidean_distance(edge.target, goal)
                    heapq.heappush(pq, (f_score, tentative_g, edge.target))

        path = self._reconstruct_path(came_from, start, goal)
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)

        return {
            "algorithm": "A* (A-Star) Search",
            "found": len(path) > 0,
            "path": path,
            "visited_order": visited_order,
            "nodes_explored": len(visited_order),
            "total_distance": self._calculate_real_distance(path),
            "effective_cost": round(g_score.get(goal, 0.0), 1) if path else 0.0,
            "execution_time_ms": elapsed_ms,
        }