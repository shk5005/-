"""GraphQuery: navigate and search the knowledge graph efficiently."""

from __future__ import annotations

import re
from pathlib import Path

from .builder import GraphBuilder


class GraphQuery:
    def __init__(self, builder: GraphBuilder):
        self._builder = builder
        self._graph: dict | None = None

    @property
    def graph(self) -> dict:
        if self._graph is None:
            self._graph = self._builder.load()
        return self._graph

    def invalidate(self) -> None:
        self._graph = None

    # ── lookup ────────────────────────────────────────────────────────────────

    def node(self, node_id: str) -> dict | None:
        return self.graph["nodes"].get(node_id)

    def neighbors(self, node_id: str) -> dict[str, list[str]]:
        """Return outgoing and incoming neighbors grouped by edge kind."""
        out: dict[str, list[str]] = {}
        inc: dict[str, list[str]] = {}
        for edge in self.graph["edges"]:
            if edge["src"] == node_id:
                out.setdefault(edge["kind"], []).append(edge["dst"])
            if edge["dst"] == node_id:
                inc.setdefault(edge["kind"], []).append(edge["src"])
        return {"outgoing": out, "incoming": inc}

    # ── search ────────────────────────────────────────────────────────────────

    def search(self, query: str, top_k: int = 10) -> list[dict]:
        """Text-search node summaries and paths; return ranked hits."""
        q = query.lower()
        results: list[tuple[int, str, dict]] = []
        for node_id, node in self.graph["nodes"].items():
            score = 0
            path_lower = node_id.lower()
            summary_lower = node.get("summary", "").lower()

            if q in path_lower:
                score += 20
            if q in summary_lower:
                score += 10

            # match each query word
            for word in q.split():
                if word in path_lower:
                    score += 5
                if word in summary_lower:
                    score += 3

                # search inside classes / functions
                for cls in node.get("classes", []):
                    if word in cls["name"].lower():
                        score += 8
                    if word in cls.get("docstring", "").lower():
                        score += 2
                for fn in node.get("functions", []):
                    if word in fn["name"].lower():
                        score += 8
                    if word in fn.get("docstring", "").lower():
                        score += 2

            if score > 0:
                results.append((score, node_id, node))

        results.sort(key=lambda x: x[0], reverse=True)
        return [{"score": s, "id": nid, **n} for s, nid, n in results[:top_k]]

    def find_symbol(self, name: str) -> list[dict]:
        """Find all nodes that define a class or function with the given name."""
        hits = []
        for node_id, node in self.graph["nodes"].items():
            for cls in node.get("classes", []):
                if cls["name"] == name:
                    hits.append({"kind": "class", "file": node_id, **cls})
            for fn in node.get("functions", []):
                if fn["name"] == name:
                    hits.append({"kind": "function", "file": node_id, **fn})
        return hits

    def call_chain(self, node_id: str, depth: int = 2) -> dict:
        """Return a small subgraph reachable from node_id up to depth."""
        visited: set[str] = set()
        result: dict[str, list[str]] = {}

        def _dfs(nid: str, d: int) -> None:
            if nid in visited or d == 0:
                return
            visited.add(nid)
            nb = self.neighbors(nid)
            result[nid] = nb.get("outgoing", {}).get("imports", []) + \
                          nb.get("outgoing", {}).get("calls", [])
            for child in result[nid]:
                _dfs(child, d - 1)

        _dfs(node_id, depth)
        return result

    # ── context builder ───────────────────────────────────────────────────────

    def context_for_query(self, query: str, max_nodes: int = 5) -> str:
        """
        Return a compact, token-efficient context string for the given query.
        This is what you pass to an LLM instead of raw file contents.
        """
        hits = self.search(query, top_k=max_nodes)
        if not hits:
            return f"No graph nodes found for query: {query!r}"

        lines = [f"## Knowledge Graph Context for: {query!r}\n"]
        for hit in hits:
            lines.append(f"### [{hit['id']}] (score={hit['score']})")
            lines.append(f"- Summary: {hit.get('summary', 'n/a')}")

            if hit.get("classes"):
                lines.append("- Classes: " + ", ".join(
                    f"{c['name']}(bases={c['bases']})" for c in hit["classes"]
                ))
            if hit.get("functions"):
                lines.append("- Functions: " + ", ".join(
                    f"{f['name']}({', '.join(f['args'])})" for f in hit["functions"]
                ))
            if hit.get("imports"):
                lines.append("- Imports: " + ", ".join(hit["imports"][:5]))

            nb = self.neighbors(hit["id"])
            out = nb.get("outgoing", {})
            if out:
                for kind, targets in out.items():
                    lines.append(f"- {kind}: " + ", ".join(targets[:5]))
            lines.append("")

        return "\n".join(lines)

    def summary_table(self) -> str:
        """One-line-per-node overview table for the entire graph."""
        g = self.graph
        lines = [f"{'File':<50} {'Type':<10} {'Lines':>6}", "-" * 70]
        for node_id, node in g["nodes"].items():
            lines.append(f"{node_id:<50} {node.get('type','?'):<10} {node.get('line_count',0):>6}")
        return "\n".join(lines)
