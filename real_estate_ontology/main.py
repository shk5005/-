from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from collections import deque
from ontology_data import ONTOLOGY

BASE_DIR = Path(__file__).parent

app = FastAPI(title="부동산 온톨로지 지식 그래프")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/api/graph")
async def get_graph():
    return ONTOLOGY


@app.get("/api/entity/{entity_id}")
async def get_entity(entity_id: str):
    nodes_map = {n["id"]: n for n in ONTOLOGY["nodes"]}
    if entity_id not in nodes_map:
        return {"error": "Entity not found"}

    node = nodes_map[entity_id]
    related_edges = [
        e for e in ONTOLOGY["edges"]
        if e["from"] == entity_id or e["to"] == entity_id
    ]

    related_nodes = []
    for edge in related_edges:
        other_id = edge["to"] if edge["from"] == entity_id else edge["from"]
        if other_id in nodes_map:
            related_nodes.append({
                "node": nodes_map[other_id],
                "relationship": edge["label"],
                "direction": "outgoing" if edge["from"] == entity_id else "incoming",
                "group": edge.get("group", "")
            })

    return {
        "entity": node,
        "relationships": related_nodes,
        "stats": {
            "total_connections": len(related_edges),
            "outgoing": len([e for e in related_edges if e["from"] == entity_id]),
            "incoming": len([e for e in related_edges if e["to"] == entity_id])
        }
    }


@app.get("/api/path/{from_id}/{to_id}")
async def find_path(from_id: str, to_id: str):
    nodes_map = {n["id"]: n for n in ONTOLOGY["nodes"]}
    graph: dict[str, list[tuple[str, str]]] = {}
    for edge in ONTOLOGY["edges"]:
        graph.setdefault(edge["from"], []).append((edge["to"], edge["label"]))

    queue: deque[tuple[str, list[str], list[str]]] = deque(
        [(from_id, [from_id], [])]
    )
    visited = {from_id}

    while queue:
        current, path, rels = queue.popleft()
        if current == to_id:
            return {
                "found": True,
                "path": path,
                "path_labels": [nodes_map[n]["korean"] for n in path],
                "relationships": rels
            }
        if len(path) >= 6:
            continue
        for neighbor, rel in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor], rels + [rel]))

    return {"found": False}


@app.get("/api/stats")
async def get_stats():
    from collections import Counter
    type_counts = Counter(n["group"] for n in ONTOLOGY["nodes"])
    rel_counts = Counter(e["group"] for e in ONTOLOGY["edges"])
    return {
        "total_nodes": len(ONTOLOGY["nodes"]),
        "total_edges": len(ONTOLOGY["edges"]),
        "node_types": dict(type_counts),
        "relationship_types": dict(rel_counts)
    }
