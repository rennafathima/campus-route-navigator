# 🧭 Smart Route & Campus Navigator

An interactive, full-stack graph pathfinding visualizer built with **Python (FastAPI)** and **HTML5 Canvas** that computes and animates optimal routes across a 14-building, 27-walkway campus network.

🔗 **Live Demo:** [https://campus-route-navigator.vercel.app/]

---

## ✨ Key Features

- **Multi-Algorithm Pathfinding Engine (Built from Scratch):**
  - **A\* (A-Star) Search:** Uses Euclidean distance heuristics to find the shortest path while exploring significantly fewer nodes.
  - **Dijkstra's Algorithm:** Guarantees optimal weighted shortest paths across campus walkways.
  - **Breadth-First Search (BFS):** Finds routes with the fewest intermediate stops.
  - **Live Algorithm Race (`Compare: Dijkstra vs A*`):** Benchmarks execution time (`ms`) and nodes explored side by side.
- **Rainy Day Mode:** Dynamically applies cost penalties to uncovered outdoor paths so algorithms prioritize sheltered walkways.
- **Interactive Obstacle Rerouting:** Click or tap any walkway directly on the map to block or unblock it in real time and watch the pathfinder dynamically reroute.
- **Step-by-Step Search Visualization:** Animates visited nodes in real time before highlighting the final optimal route on a responsive cyber-network canvas.
- **Mobile-First Responsive Design:** Automatically adapts layout, scales touch coordinates accurately, and prioritizes the interactive map viewport on mobile devices.

---

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Pydantic, Uvicorn
- **Core Algorithms & Data Structures:** Object-Oriented Adjacency List Graph, Priority Queue (`heapq`), BFS, Dijkstra's Algorithm, A* Search
- **Frontend:** HTML5 Canvas, Vanilla JavaScript (ES6+), Responsive CSS3
- **Deployment:** Git, GitHub, Vercel (`@vercel/python`)

---

## 📂 Project Structure

- `engine/`
  - `__init__.py`
  - `campus_data.py` — 14 campus locations & 27 weighted walkways (covered/open)
  - `graph.py` — OOP `Node`, `Edge`, and `Graph` adjacency-list implementation
  - `pathfinder.py` — BFS, Dijkstra, and A* pathfinding algorithms
- `frontend/`
  - `index.html` — Responsive UI layout & control panel
  - `style.css` — Holographic cyber-network theme & mobile media queries
  - `script.js` — HTML5 Canvas renderer, touch coordinate scaling & search animation
- `main.py` — FastAPI server & REST endpoints (`/api/map`, `/api/route`)
- `schemas.py` — Pydantic request validation models
- `requirements.txt` — Python dependencies
- `vercel.json` — Vercel serverless routing configuration
- `README.md` — Project documentation

---

## 🧠 How It Works

1. **Graph Modeling (`engine/graph.py` & `engine/campus_data.py`):**
   - Campus buildings are represented as `Node` objects with `(x, y)` coordinates, categories, and unique IDs.
   - Walkways are represented as undirected weighted `Edge` objects storing physical distance in meters and a boolean `is_covered` flag.
2. **Dynamic Edge Weighting (`engine/pathfinder.py`):**
   - Under normal conditions, edge weight equals physical distance.
   - When **Rainy Day Mode** is enabled, uncovered walkways incur a multiplier penalty so Dijkstra and A* naturally prefer covered corridors unless the detour is significantly longer.
   - Any user-blocked walkway pairs are skipped dynamically during neighbor traversal.
3. **Client-Server Architecture (`main.py` & `frontend/script.js`):**
   - On page load, the frontend fetches the graph topology from `GET /api/map` and renders the network onto an HTML5 `<canvas>`.
   - When a user requests a route, `POST /api/route` returns both the step-by-step `visited_order` array and the final `path`, allowing the frontend to animate the algorithm's exploration phase before drawing the shortest route.

---

## 🚀 Run Locally

1. **Clone the repository:**

```bash
git clone https://github.com/rennafathima/campus-route-navigator.git
cd campus-route-navigator

Create and activate a virtual environment:

Bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
Install dependencies:

Bash
pip install -r requirements.txt
Start the FastAPI server:

Bash
uvicorn main:app --reload
Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

🔌 API Endpoints
GET /api/map — Returns all 14 building nodes (x, y, category) and 27 walkways (distance, is_covered).

POST /api/route — Accepts start, goal, algorithm, rainy_mode, and blocked_paths; returns visited order, optimal path, distance, and execution metrics.

Sample POST /api/route Request
JSON
{
  "start": "main_gate",
  "goal": "boys_hostel",
  "algorithm": "astar",
  "rainy_mode": true,
  "blocked_paths": [
    ["central_library", "cs_block"]
  ]
}
🔮 Future Improvements
Add turn-by-turn text directions alongside the visual path.

Support custom campus map uploads via JSON.

Add accessibility mode (step-free/ramp-only routing).

👩‍💻 Author
Renna Fathima

GitHub: @rennafathima

