"""Analyze markdown files: extract headings, links, and wiki-links."""

import re
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$", re.MULTILINE)
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")


def analyze_markdown(path: Path) -> dict:
    source = path.read_text(errors="replace")
    headings = [{"level": len(m.group(1)), "text": m.group(2)} for m in HEADING_RE.finditer(source)]
    md_links = [{"label": m.group(1), "url": m.group(2)} for m in MD_LINK_RE.finditer(source)]
    wiki_links = [m.group(1) for m in WIKILINK_RE.finditer(source)]
    line_count = source.count("\n") + 1

    title = headings[0]["text"] if headings else path.stem
    return {
        "type": "markdown",
        "path": str(path),
        "title": title,
        "headings": headings,
        "md_links": md_links,
        "wiki_links": wiki_links,
        "line_count": line_count,
        "summary": f"{path.name}: {len(headings)} headings, {len(wiki_links)} wiki-links",
    }
