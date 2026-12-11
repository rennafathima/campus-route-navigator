from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from engine.campus_data import build_default_campus
from engine.pathfinder import Pathfinder
from schemas import RouteRequest

app = FastAPI(title="Smart Route & Campus Navigator")

campus = build_default_campus()
pathfinder = Pathfinder(campus)

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"


@app.get("/api/map")
def get_campus_map():
    nodes = [node.to_dict() for node in campus.nodes.values()]

    seen_pairs = set()
    edges = []
    for node_id, neighbors in campus.adjacency_list.items():
        for edge in neighbors:
            pair = tuple(sorted((edge.source, edge.target)))
            if pair not in seen_pairs:
                seen_pairs.add(pair)
                edges.append(edge.to_dict())

    return {"nodes": nodes, "edges": edges}


@app.post("/api/route")
def calculate_route(req: RouteRequest):
    """Computes the shortest route using BFS, Dijkstra, A*, or compares Dijkstra vs A*."""
    if req.start not in campus.nodes or req.goal not in campus.nodes:
        raise HTTPException(status_code=400, detail="Invalid start or goal location ID.")

    if req.algorithm == "bfs":
        return {"mode": "single", "result": pathfinder.bfs(req.start, req.goal, req.blocked_paths)}

    if req.algorithm == "dijkstra":
        return {
            "mode": "single",
            "result": pathfinder.dijkstra(req.start, req.goal, req.rainy_mode, req.blocked_paths),
        }

    if req.algorithm == "astar":
        return {
            "mode": "single",
            "result": pathfinder.astar(req.start, req.goal, req.rainy_mode, req.blocked_paths),
        }

    dijkstra_res = pathfinder.dijkstra(req.start, req.goal, req.rainy_mode, req.blocked_paths)
    astar_res = pathfinder.astar(req.start, req.goal, req.rainy_mode, req.blocked_paths)
    return {
        "mode": "compare",
        "dijkstra": dijkstra_res,
        "astar": astar_res,
    }


if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
def serve_index():
    """Serves the main interactive web interface."""
    index_file = FRONTEND_DIR / "index.html"
    if not index_file.exists():
        return {"message": "Backend is running! Frontend index.html not created yet."}
    return FileResponse(str(index_file))