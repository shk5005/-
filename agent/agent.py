"""WikiGraphAgent: Claude-powered agent that navigates a knowledge graph and LLM Wiki."""

from __future__ import annotations

import json
import os
from pathlib import Path

import anthropic

from graphify.builder import GraphBuilder
from graphify.query import GraphQuery
from wiki.manager import WikiManager

from .tools import TOOLS

MODEL = "claude-sonnet-5"

SYSTEM_PROMPT = """\
You are an expert software assistant with two powerful tools:

1. **Knowledge Graph (Graphify)**: A structural map of the codebase. Use `graph_search` first
   to locate relevant files/symbols without reading full source. Only call `read_file` for files
   that are actually necessary. This saves ~70x tokens.

2. **LLM Wiki**: A persistent knowledge base that grows over time. Always check `wiki_search`
   before answering — the wiki may already contain the answer. After answering, use `wiki_upsert`
   to save new findings so future queries benefit (compounding knowledge).

## Workflow
1. `wiki_search` — check existing knowledge first
2. `graph_search` — locate relevant nodes in the codebase
3. `graph_node` / `find_symbol` — get structural details without reading files
4. `read_file` — only read files confirmed relevant by the graph
5. Answer the question clearly
6. `wiki_upsert` — persist new findings with [[wiki-links]] to related pages

Be concise and structured. Prefer graph context over raw file reads.
"""


class WikiGraphAgent:
    def __init__(
        self,
        project_dir: str | Path = ".",
        wiki_dir: str | Path = "wiki",
        graph_dir: str | Path = ".graphify",
        api_key: str | None = None,
        verbose: bool = False,
    ):
        self.project_dir = Path(project_dir).resolve()
        self.wiki = WikiManager(wiki_dir)
        self.builder = GraphBuilder(project_dir, graph_dir)
        self.query = GraphQuery(self.builder)
        self.client = anthropic.Anthropic(api_key=api_key or os.environ["ANTHROPIC_API_KEY"])
        self.verbose = verbose
        self._messages: list[dict] = []

    # ── public API ────────────────────────────────────────────────────────────

    def build_graph(self, force: bool = False) -> dict:
        """Build (or rebuild) the knowledge graph."""
        graph = self.builder.build(force=force)
        self.query.invalidate()
        return self.builder.stats()

    def ask(self, question: str) -> str:
        """Send a question to the agent and return the final text answer."""
        self._messages.append({"role": "user", "content": question})
        response_text = self._run_loop()
        return response_text

    def reset(self) -> None:
        """Clear conversation history."""
        self._messages = []

    # ── agent loop ────────────────────────────────────────────────────────────

    def _run_loop(self) -> str:
        while True:
            response = self.client.messages.create(
                model=MODEL,
                max_tokens=4096,
                system=SYSTEM_PROMPT,
                tools=TOOLS,
                messages=self._messages,
            )

            if self.verbose:
                print(f"[agent] stop_reason={response.stop_reason}")

            # Collect text blocks and tool calls
            tool_uses = []
            text_parts = []
            for block in response.content:
                if block.type == "text":
                    text_parts.append(block.text)
                elif block.type == "tool_use":
                    tool_uses.append(block)

            # Add assistant turn
            self._messages.append({"role": "assistant", "content": response.content})

            if response.stop_reason == "end_turn" or not tool_uses:
                return "\n".join(text_parts)

            # Execute all tool calls and add results
            tool_results = []
            for tu in tool_uses:
                if self.verbose:
                    print(f"[tool] {tu.name}({json.dumps(tu.input, ensure_ascii=False)[:120]})")
                result = self._dispatch(tu.name, tu.input)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tu.id,
                    "content": result,
                })

            self._messages.append({"role": "user", "content": tool_results})

    # ── tool dispatcher ───────────────────────────────────────────────────────

    def _dispatch(self, name: str, inp: dict) -> str:
        try:
            if name == "graph_search":
                hits = self.query.search(inp["query"], top_k=inp.get("top_k", 5))
                if not hits:
                    return "No matching nodes found."
                return json.dumps([self._slim_node(h) for h in hits], indent=2)

            if name == "graph_node":
                node = self.query.node(inp["node_id"])
                if node is None:
                    return f"Node '{inp['node_id']}' not found in graph."
                return json.dumps(node, indent=2)

            if name == "graph_neighbors":
                return json.dumps(self.query.neighbors(inp["node_id"]), indent=2)

            if name == "find_symbol":
                hits = self.query.find_symbol(inp["name"])
                if not hits:
                    return f"Symbol '{inp['name']}' not found."
                return json.dumps(hits, indent=2)

            if name == "read_file":
                path = self.project_dir / inp["path"]
                if not path.exists():
                    return f"File not found: {inp['path']}"
                content = path.read_text(errors="replace")
                lines_opt = inp.get("lines")
                if lines_opt:
                    all_lines = content.splitlines()
                    start = lines_opt.get("start", 1) - 1
                    end = lines_opt.get("end", len(all_lines))
                    content = "\n".join(all_lines[start:end])
                return content

            if name == "wiki_search":
                results = self.wiki.search(inp["query"])
                if not results:
                    return "No wiki pages found."
                return json.dumps(results[:5], indent=2)

            if name == "wiki_read":
                return self.wiki.read(inp["slug"])

            if name == "wiki_upsert":
                slug = self.wiki.upsert(
                    title=inp["title"],
                    body=inp["body"],
                    tags=inp.get("tags"),
                )
                return f"Wiki page saved: {slug}"

            if name == "wiki_list":
                pages = self.wiki.list_pages()
                return json.dumps(pages, indent=2)

            return f"Unknown tool: {name}"

        except Exception as exc:
            return f"Tool error ({name}): {exc}"

    # ── helpers ───────────────────────────────────────────────────────────────

    @staticmethod
    def _slim_node(node: dict) -> dict:
        """Return a token-efficient subset of a node for search results."""
        keys = ("id", "score", "type", "summary", "line_count")
        slim = {k: node[k] for k in keys if k in node}
        if node.get("classes"):
            slim["classes"] = [c["name"] for c in node["classes"]]
        if node.get("functions"):
            slim["functions"] = [f["name"] for f in node["functions"]]
        return slim
