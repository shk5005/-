"""Parse wiki-flavored markdown: extract [[wiki-links]], tags, and frontmatter."""

import re
from dataclasses import dataclass, field
from typing import Optional

WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
TAG_RE = re.compile(r"^tags:\s*\[([^\]]*)\]", re.MULTILINE)
TITLE_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


@dataclass
class ParsedPage:
    title: str
    body: str
    links: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    frontmatter: dict = field(default_factory=dict)


def slugify(text: str) -> str:
    """Convert title text to a filesystem-safe slug."""
    return re.sub(r"[^\w\-]", "-", text.lower().strip()).strip("-")


def parse_frontmatter(raw: str) -> tuple[dict, str]:
    """Strip YAML-style frontmatter and return (meta dict, body)."""
    m = FRONTMATTER_RE.match(raw)
    if not m:
        return {}, raw

    meta: dict = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, _, val = line.partition(":")
            meta[key.strip()] = val.strip()

    tag_match = TAG_RE.search(m.group(1))
    if tag_match:
        meta["tags"] = [t.strip().strip('"\'') for t in tag_match.group(1).split(",") if t.strip()]

    return meta, raw[m.end():]


def extract_links(body: str) -> list[str]:
    """Return all [[target]] slugs found in body."""
    return [slugify(m.group(1)) for m in WIKILINK_RE.finditer(body)]


def infer_title(slug: str, body: str) -> str:
    m = TITLE_RE.search(body)
    if m:
        return m.group(1).strip()
    return slug.replace("-", " ").title()


def render_wikilinks(body: str, exists_fn=None) -> str:
    """Replace [[Target]] with markdown links; mark missing pages."""
    def replace(m: re.Match) -> str:
        target = m.group(1)
        label = m.group(2) or target
        slug = slugify(target)
        if exists_fn and not exists_fn(slug):
            return f"**{label}** *(missing)*"
        return f"[{label}]({slug}.md)"

    return WIKILINK_RE.sub(replace, body)


def parse_page(raw: str, slug: str) -> ParsedPage:
    meta, body = parse_frontmatter(raw)
    links = extract_links(body)
    tags = meta.get("tags", [])
    if isinstance(tags, str):
        tags = [t.strip() for t in tags.split(",")]
    title = meta.get("title") or infer_title(slug, body)
    return ParsedPage(title=title, body=body, links=links, tags=tags, frontmatter=meta)
