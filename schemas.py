from typing import Literal
from pydantic import BaseModel, Field


class RouteRequest(BaseModel):

    start: str = Field(..., description="Starting location node ID (e.g., 'main_gate')")
    goal: str = Field(..., description="Destination location node ID (e.g., 'cs_block')")
    algorithm: Literal["bfs", "dijkstra", "astar", "compare"] = Field(
        default="astar",
        description="Pathfinding algorithm to run, or 'compare' to race Dijkstra vs A*",
    )
    rainy_mode: bool = Field(
        default=False,
        description="If True, penalizes uncovered outdoor paths by 2.5x",
    )
    blocked_paths: list[list[str]] = Field(
        default_factory=list,
        description="List of blocked walkway pairs, e.g. [['main_gate', 'admin_block']]",
    )