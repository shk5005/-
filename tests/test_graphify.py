"""Tests for the Graphify knowledge graph system."""

import pytest
from pathlib import Path

from graphify.builder import GraphBuilder
from graphify.query import GraphQuery
from graphify.analyzers.python_analyzer import analyze_python
from graphify.analyzers.markdown_analyzer import analyze_markdown


# ── analyzer tests ────────────────────────────────────────────────────────────

def test_analyze_python_classes(tmp_path):
    src = tmp_path / "models.py"
    src.write_text(
        "class User:\n"
        "    def __init__(self): pass\n"
        "    def greet(self): return 'hi'\n"
        "\n"
        "class Admin(User):\n"
        "    pass\n"
    )
    result = analyze_python(src)
    names = [c["name"] for c in result["classes"]]
    assert "User" in names
    assert "Admin" in names
    admin = next(c for c in result["classes"] if c["name"] == "Admin")
    assert "User" in admin["bases"]


def test_analyze_python_functions(tmp_path):
    src = tmp_path / "utils.py"
    src.write_text(
        "def add(a, b):\n"
        "    return a + b\n"
        "\n"
        "def multiply(x, y):\n"
        "    return x * y\n"
    )
    result = analyze_python(src)
    fn_names = [f["name"] for f in result["functions"]]
    assert "add" in fn_names
    assert "multiply" in fn_names


def test_analyze_python_imports(tmp_path):
    src = tmp_path / "app.py"
    src.write_text("import os\nfrom pathlib import Path\n")
    result = analyze_python(src)
    assert "os" in result["imports"]
    assert any("pathlib" in imp for imp in result["imports"])


def test_analyze_markdown(tmp_path):
    md = tmp_path / "notes.md"
    md.write_text("# My Notes\n\n## Section 1\n\nSee [[python]] and [[ml]].\n")
    result = analyze_markdown(md)
    assert result["title"] == "My Notes"
    assert len(result["headings"]) == 2
    assert "python" in result["wiki_links"]
    assert "ml" in result["wiki_links"]


def test_analyze_python_syntax_error(tmp_path):
    src = tmp_path / "broken.py"
    src.write_text("def broken(\n")
    result = analyze_python(src)
    assert result["type"] == "python"
    assert result["classes"] == []


# ── builder tests ─────────────────────────────────────────────────────────────

@pytest.fixture
def mini_project(tmp_path):
    """Create a tiny fake project for testing."""
    (tmp_path / "models.py").write_text(
        "class User:\n    def save(self): pass\n"
    )
    (tmp_path / "auth.py").write_text(
        "from models import User\n\ndef login(user: User): pass\n"
    )
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "readme.md").write_text(
        "# Readme\n\nSee [[auth]] and [[models]].\n"
    )
    return tmp_path


def test_build_graph(mini_project, tmp_path):
    builder = GraphBuilder(mini_project, graph_dir=tmp_path / ".graphify")
    g = builder.build()
    assert "models.py" in g["nodes"]
    assert "auth.py" in g["nodes"]
    assert "docs/readme.md" in g["nodes"]


def test_build_graph_edges(mini_project, tmp_path):
    builder = GraphBuilder(mini_project, graph_dir=tmp_path / ".graphify")
    g = builder.build()
    edge_srcs = [e["src"] for e in g["edges"]]
    assert "auth.py" in edge_srcs


def test_builder_stats(mini_project, tmp_path):
    builder = GraphBuilder(mini_project, graph_dir=tmp_path / ".graphify")
    builder.build()
    stats = builder.stats()
    assert stats["nodes"] >= 3
    assert "python" in stats["by_type"]
    assert "markdown" in stats["by_type"]


# ── query tests ───────────────────────────────────────────────────────────────

@pytest.fixture
def gq(mini_project, tmp_path):
    builder = GraphBuilder(mini_project, graph_dir=tmp_path / ".graphify")
    builder.build()
    return GraphQuery(builder)


def test_search_returns_results(gq):
    hits = gq.search("User")
    assert len(hits) > 0
    assert hits[0]["score"] > 0


def test_search_ranks_by_relevance(gq):
    hits = gq.search("User")
    scores = [h["score"] for h in hits]
    assert scores == sorted(scores, reverse=True)


def test_find_symbol(gq):
    hits = gq.find_symbol("User")
    assert any(h["kind"] == "class" for h in hits)
    assert any(h["file"] == "models.py" for h in hits)


def test_node_lookup(gq):
    node = gq.node("models.py")
    assert node is not None
    assert node["type"] == "python"


def test_node_not_found(gq):
    assert gq.node("nonexistent.py") is None


def test_neighbors(gq):
    nb = gq.neighbors("auth.py")
    assert "outgoing" in nb
    assert "incoming" in nb


def test_context_for_query(gq):
    ctx = gq.context_for_query("login")
    assert "Knowledge Graph Context" in ctx
    assert "login" in ctx.lower()
