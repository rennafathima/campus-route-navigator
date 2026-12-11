const canvas = document.getElementById("campus-canvas");
const ctx = canvas.getContext("2d");

const startSelect = document.getElementById("start-select");
const goalSelect = document.getElementById("goal-select");
const algoSelect = document.getElementById("algo-select");
const rainyToggle = document.getElementById("rainy-toggle");
const findBtn = document.getElementById("find-btn");
const resetBlocksBtn = document.getElementById("reset-blocks-btn");
const statsBox = document.getElementById("stats-box");

let nodes = [];
let edges = [];
let nodeMap = {};
let blockedPaths = []; // Stores pairs like ["main_gate", "admin_block"]
let exploredNodes = new Set();
let finalPath = [];
let clickToggleStart = true;

async function loadMap() {
  const res = await fetch("/api/map");
  const data = await res.json();
  nodes = data.nodes;
  edges = data.edges;

  nodes.forEach((n) => {
    nodeMap[n.id] = n;
    startSelect.add(new Option(n.name, n.id));
    goalSelect.add(new Option(n.name, n.id));
  });

  startSelect.value = "main_gate";
  goalSelect.value = "boys_hostel";
  drawMap();
}

function isBlocked(id1, id2) {
  return blockedPaths.some(
    ([a, b]) => (a === id1 && b === id2) || (a === id2 && b === id1)
  );
}

function isOnFinalPath(id1, id2) {
  for (let i = 0; i < finalPath.length - 1; i++) {
    const a = finalPath[i];
    const b = finalPath[i + 1];
    if ((a === id1 && b === id2) || (a === id2 && b === id1)) return true;
  }
  return false;
}

function drawMap() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  edges.forEach((edge) => {
    const n1 = nodeMap[edge.source];
    const n2 = nodeMap[edge.target];
    const blocked = isBlocked(edge.source, edge.target);
    const onRoute = isOnFinalPath(edge.source, edge.target);

    ctx.beginPath();
    ctx.moveTo(n1.x, n1.y);
    ctx.lineTo(n2.x, n2.y);

    if (blocked) {
      ctx.strokeStyle = "#ef4444";
      ctx.lineWidth = 4;
      ctx.setLineDash([6, 6]);
    } else if (onRoute) {
      ctx.strokeStyle = "#10b981"; 
      ctx.lineWidth = 5;
      ctx.setLineDash([]);
    } else if (edge.is_covered) {
      ctx.strokeStyle = "#38bdf8"; 
      ctx.lineWidth = 3;
      ctx.setLineDash([]);
    } else {
      ctx.strokeStyle = "#475569"; 
      ctx.lineWidth = 2;
      ctx.setLineDash([]);
    }
    ctx.stroke();
    ctx.setLineDash([]);

    const midX = (n1.x + n2.x) / 2;
    const midY = (n1.y + n2.y) / 2;
    ctx.fillStyle = "#94a3b8";
    ctx.font = "11px sans-serif";
    ctx.fillText(blocked ? "BLOCKED" : `${edge.distance}m`, midX + 4, midY - 4);
  });

  nodes.forEach((node) => {
    const isStart = node.id === startSelect.value;
    const isGoal = node.id === goalSelect.value;
    const inRoute = finalPath.includes(node.id);
    const explored = exploredNodes.has(node.id);

    ctx.beginPath();
    ctx.arc(node.x, node.y, isStart || isGoal ? 11 : 8, 0, Math.PI * 2);

    if (isStart) ctx.fillStyle = "#38bdf8";
    else if (isGoal) ctx.fillStyle = "#f43f5e";
    else if (inRoute) ctx.fillStyle = "#10b981";
    else if (explored) ctx.fillStyle = "#f59e0b";
    else ctx.fillStyle = "#e2e8f0";

    ctx.fill();
    ctx.strokeStyle = "#0f172a";
    ctx.lineWidth = 2;
    ctx.stroke();

    // Building name label (slightly larger on mobile for readability)
    const isMobile = window.innerWidth <= 960;
    ctx.fillStyle = "#ecfeff";
    ctx.font = isMobile ? "bold 14px sans-serif" : "bold 12px sans-serif";
    ctx.fillText(node.name, node.x - 32, node.y - 15);
  });
}
canvas.scrollIntoView({ behavior: "smooth", block: "nearest" });

async function findRoute() {
  exploredNodes.clear();
  finalPath = [];
  drawMap();

  const payload = {
    start: startSelect.value,
    goal: goalSelect.value,
    algorithm: algoSelect.value,
    rainy_mode: rainyToggle.checked,
    blocked_paths: blockedPaths,
  };

  const res = await fetch("/api/route", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await res.json();

  if (data.mode === "compare") {
    const d = data.dijkstra;
    const a = data.astar;
    await animateSearch(a.visited_order, a.path);
    statsBox.classList.remove("hidden");
    statsBox.innerHTML = `
      <strong>Dijkstra vs A* Race</strong><br/>
      • <b>Dijkstra:</b> ${d.total_distance}m | Explored <b>${d.nodes_explored}</b> nodes (${d.execution_time_ms} ms)<br/>
      • <b>A* Search:</b> ${a.total_distance}m | Explored <b>${a.nodes_explored}</b> nodes (${a.execution_time_ms} ms)
    `;
  } else {
    const r = data.result;
    if (!r.found) {
      statsBox.classList.remove("hidden");
      statsBox.innerHTML = `<strong>No Route Found!</strong> Try unblocking a walkway.`;
      return;
    }
    await animateSearch(r.visited_order, r.path);
    statsBox.classList.remove("hidden");
    statsBox.innerHTML = `
      <strong>${r.algorithm}</strong><br/>
      • <b>Distance:</b> ${r.total_distance} meters<br/>
      • <b>Effective Cost:</b> ${r.effective_cost}<br/>
      • <b>Nodes Explored:</b> ${r.nodes_explored} / ${nodes.length}<br/>
      • <b>Time:</b> ${r.execution_time_ms} ms
    `;
  }
}

function animateSearch(visitedOrder, path) {
  return new Promise((resolve) => {
    let i = 0;
    const timer = setInterval(() => {
      if (i < visitedOrder.length) {
        exploredNodes.add(visitedOrder[i]);
        drawMap();
        i++;
      } else {
        clearInterval(timer);
        finalPath = path;
        drawMap();
        resolve();
      }
    }, 90);
  });
}

canvas.addEventListener("click", (e) => {
  const rect = canvas.getBoundingClientRect();
  const scaleX = canvas.width / rect.width;
  const scaleY = canvas.height / rect.height;
  const clickX = (e.clientX - rect.left) * scaleX;
  const clickY = (e.clientY - rect.top) * scaleY;

  for (const node of nodes) {
    if (Math.hypot(clickX - node.x, clickY - node.y) <= 15) {
      if (clickToggleStart) startSelect.value = node.id;
      else goalSelect.value = node.id;
      clickToggleStart = !clickToggleStart;
      exploredNodes.clear();
      finalPath = [];
      drawMap();
      return;
    }
  }

  for (const edge of edges) {
    const n1 = nodeMap[edge.source];
    const n2 = nodeMap[edge.target];
    const distToMid = Math.hypot(
      clickX - (n1.x + n2.x) / 2,
      clickY - (n1.y + n2.y) / 2
    );
    if (distToMid <= 22) {
      if (isBlocked(edge.source, edge.target)) {
        blockedPaths = blockedPaths.filter(
          ([a, b]) =>
            !((a === edge.source && b === edge.target) ||
              (a === edge.target && b === edge.source))
        );
      } else {
        blockedPaths.push([edge.source, edge.target]);
      }
      exploredNodes.clear();
      finalPath = [];
      drawMap();
      return;
    }
  }
});

findBtn.addEventListener("click", findRoute);
startSelect.addEventListener("change", () => { exploredNodes.clear(); finalPath = []; drawMap(); });
goalSelect.addEventListener("change", () => { exploredNodes.clear(); finalPath = []; drawMap(); });
resetBlocksBtn.addEventListener("click", () => {
  blockedPaths = [];
  exploredNodes.clear();
  finalPath = [];
  drawMap();
});

loadMap();