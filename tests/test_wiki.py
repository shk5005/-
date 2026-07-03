"""Tests for the LLM Wiki system."""

import pytest
from pathlib import Path
from wiki.manager import WikiManager
from wiki.parser import parse_page, slugify, extract_links


# ── parser tests ──────────────────────────────────────────────────────────────

def test_slugify():
    assert slugify("Hello World") == "hello-world"
    assert slugify("Python 3.11") == "python-3-11"
    assert slugify("  trim  ") == "trim"


def test_extract_links():
    body = "See [[Machine Learning]] and [[Python|Py]] for more."
    links = extract_links(body)
    assert "machine-learning" in links
    assert "python" in links


def test_parse_page_with_frontmatter():
    raw = "---\ntitle: Python\ntags: [lang, programming]\n---\n\n# Python\n\nSee [[numpy]].\n"
    page = parse_page(raw, "python")
    assert page.title == "Python"
    assert "numpy" in page.links
    assert "lang" in page.tags


def test_parse_page_no_frontmatter():
    raw = "# My Topic\n\nSome text with [[a-link]]."
    page = parse_page(raw, "my-topic")
    assert page.title == "My Topic"
    assert "a-link" in page.links


# ── manager tests ─────────────────────────────────────────────────────────────

@pytest.fixture
def wiki(tmp_path):
    return WikiManager(root=tmp_path / "wiki")


def test_create_and_read(wiki):
    slug = wiki.create("My Topic", "Some content with [[related]].", tags=["test"])
    assert slug == "my-topic"
    content = wiki.read("my-topic")
    assert "My Topic" in content
    assert "Some content" in content


def test_create_duplicate_raises(wiki):
    wiki.create("Topic", "body")
    with pytest.raises(FileExistsError):
        wiki.create("Topic", "other body")


def test_upsert_creates_then_updates(wiki):
    slug1 = wiki.upsert("Topic A", "first")
    slug2 = wiki.upsert("Topic A", "updated")
    assert slug1 == slug2
    assert "updated" in wiki.read(slug1)


def test_delete(wiki):
    wiki.create("Temp", "content")
    wiki.delete("temp")
    assert not wiki.exists("temp")


def test_search_by_title(wiki):
    wiki.create("Machine Learning", "neural networks")
    wiki.create("Deep Learning", "transformers")
    results = wiki.search("machine")
    assert any(r["slug"] == "machine-learning" for r in results)


def test_backlinks(wiki):
    wiki.create("A", "links to [[b]]")
    wiki.create("B", "independent page")
    bl = wiki.backlinks("b")
    assert "a" in bl


def test_index_links(wiki):
    wiki.create("Source", "See [[target-page]].")
    pages = wiki.list_pages()
    source = next(p for p in pages if p["slug"] == "source")
    assert "target-page" in source["links"]


def test_stats(wiki):
    wiki.create("One", "[[two]]")
    wiki.create("Two", "standalone")
    s = wiki.stats()
    assert s["total_pages"] == 2
    assert s["total_links"] >= 1
