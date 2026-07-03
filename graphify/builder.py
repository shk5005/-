"""GraphBuilder: scan a directory and produce a knowledge graph as JSON."""

import json
import os
from pathlib import Path

from .analyzers import analyze_python, analyze_markdown, analyze_generic

IGNORE_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".graphify", "dist", "build"}
IGNORE_SUFFIXES = {".pyc", ".pyo", ".so", ".egg-info", ".lock", ".DS_Store"}


class GraphBuilder:
    def __init__(self, target: str | Path, graph_dir: str | Path = ".graphify"):
        self.target = Path(target).resolve()
        self.graph_dir = Path(graph_dir)
        self.graph_path = self.graph_dir / "graph.json"
        self.graph_dir.mkdir(parents=True, exist_ok=True)

    # ── build ─────────────────────────────────────────────────────────────────

    def build(self, force: bool = False) -> dict:
        """Scan target and build (or rebuild) the graph. Returns graph dict."""
        if self.graph_path.exists() and not force:
            return self.load()

        nodes: dict[str, dict] = {}
        edges: list[dict] = []

        for path in self._iter_files():
            rel = str(path.relative_to(self.target))
            node_id = rel
            meta = self._analyze(path)
            nodes[node_id] = {"id": node_id, "rel_path": rel, **meta}

        # Build edges from import/link relationships
        for node_id, node in nodes.items():
            if node["type"] == "python":
                for imp in node.get("imports", []):
                    target_id = self._resolve_import(imp, nodes)
                    if target_id:
                        edges.append({"src": node_id, "dst": target_id, "kind": "imports"})
                for cls in node.get("classes", []):
                    for base in cls.get("bases", []):
                        target_id = self._find_class(base, nodes)
                        if target_id:
                            edges.append({"src": node_id, "dst": target_id, "kind": "inherits"})
            elif node["type"] == "markdown":
                for wl in node.get("wiki_links", []):
                    edges.append({"src": node_id, "dst": wl, "kind": "wiki-link"})

        graph = {"nodes": nodes, "edges": edges, "target": str(self.target)}
        self.graph_path.write_text(json.dumps(graph, indent=2, ensure_ascii=False))
        return graph

    def load(self) -> dict:
        if not self.graph_path.exists():
            raise FileNotFoundError("Graph not built yet. Run build() first.")
        return json.loads(self.graph_path.read_text())

    def stats(self) -> dict:
        g = self.load()
        type_counts: dict[str, int] = {}
        for node in g["nodes"].values():
            t = node.get("type", "unknown")
            type_counts[t] = type_counts.get(t, 0) + 1
        return {
            "nodes": len(g["nodes"]),
            "edges": len(g["edges"]),
            "by_type": type_counts,
        }

    # ── internals ─────────────────────────────────────────────────────────────

    def _iter_files(self):
        for root, dirs, files in os.walk(self.target):
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
            for fname in files:
                p = Path(root) / fname
                if p.suffix not in IGNORE_SUFFIXES:
                    yield p

    def _analyze(self, path: Path) -> dict:
        suffix = path.suffix.lower()
        if suffix == ".py":
            return analyze_python(path)
        if suffix in {".md", ".markdown"}:
            return analyze_markdown(path)
        return analyze_generic(path)

    def _resolve_import(self, imp: str, nodes: dict) -> str | None:
        """Try to find a node that corresponds to a Python import string."""
        parts = imp.split(".")
        for length in range(len(parts), 0, -1):
            candidate = "/".join(parts[:length]) + ".py"
            if candidate in nodes:
                return candidate
        return None

    def _find_class(self, name: str, nodes: dict) -> str | None:
        for node_id, node in nodes.items():
            if node["type"] == "python":
                for cls in node.get("classes", []):
                    if cls["name"] == name:
                        return node_id
        return None
