"""WikiManager: create, read, update, delete wiki pages and maintain the link index."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

from .parser import parse_page, slugify, render_wikilinks


class WikiManager:
    def __init__(self, root: str | Path = "wiki"):
        self.root = Path(root)
        self.pages_dir = self.root / "pages"
        self.index_path = self.root / "index.json"
        self._ensure_dirs()
        self._index: dict = self._load_index()

    # ── setup ────────────────────────────────────────────────────────────────

    def _ensure_dirs(self) -> None:
        self.pages_dir.mkdir(parents=True, exist_ok=True)

    def _load_index(self) -> dict:
        if self.index_path.exists():
            return json.loads(self.index_path.read_text())
        return {"pages": {}, "backlinks": {}}

    def _save_index(self) -> None:
        self.index_path.write_text(json.dumps(self._index, indent=2, ensure_ascii=False))

    # ── helpers ───────────────────────────────────────────────────────────────

    def _page_path(self, slug: str) -> Path:
        return self.pages_dir / f"{slug}.md"

    def _now(self) -> str:
        return datetime.now(timezone.utc).isoformat()

    def _update_backlinks(self, slug: str, links: list[str]) -> None:
        """Remove old backlink entries for slug, then add new ones."""
        bl = self._index["backlinks"]
        # remove stale
        for target, sources in list(bl.items()):
            if slug in sources:
                sources.remove(slug)
                if not sources:
                    del bl[target]
        # add fresh
        for target in links:
            bl.setdefault(target, [])
            if slug not in bl[target]:
                bl[target].append(slug)

    # ── public API ────────────────────────────────────────────────────────────

    def create(self, title: str, body: str, tags: list[str] | None = None) -> str:
        """Create a new page and return its slug."""
        slug = slugify(title)
        if self._page_path(slug).exists():
            raise FileExistsError(f"Page '{slug}' already exists. Use update() instead.")

        tags = tags or []
        tag_line = f"tags: [{', '.join(tags)}]" if tags else "tags: []"
        now = self._now()
        content = f"---\ntitle: {title}\n{tag_line}\ncreated: {now}\nupdated: {now}\n---\n\n# {title}\n\n{body}\n"
        self._page_path(slug).write_text(content)
        parsed = parse_page(content, slug)
        self._index["pages"][slug] = {
            "title": title,
            "tags": tags,
            "links": parsed.links,
            "created": now,
            "updated": now,
        }
        self._update_backlinks(slug, parsed.links)
        self._save_index()
        return slug

    def read(self, slug: str, render_links: bool = False) -> str:
        """Return raw markdown (or rendered with links) for a page."""
        path = self._page_path(slug)
        if not path.exists():
            raise FileNotFoundError(f"Wiki page '{slug}' not found.")
        content = path.read_text()
        if render_links:
            _, body = content.split("---\n", 2)[2:][0] if content.startswith("---") else ("", content)
            return render_wikilinks(content, exists_fn=lambda s: self._page_path(s).exists())
        return content

    def update(self, slug: str, body: str | None = None, tags: list[str] | None = None) -> None:
        """Patch body and/or tags of an existing page."""
        path = self._page_path(slug)
        if not path.exists():
            raise FileNotFoundError(f"Wiki page '{slug}' not found.")

        raw = path.read_text()
        lines = raw.split("\n")

        # Extract frontmatter block
        if raw.startswith("---"):
            end = raw.index("---\n", 4)
            fm_block = raw[4:end]
            rest = raw[end + 4:]
        else:
            fm_block = ""
            rest = raw

        if tags is not None:
            fm_block = "\n".join(
                line if not line.startswith("tags:") else f"tags: [{', '.join(tags)}]"
                for line in fm_block.splitlines()
            )
            # Update index tags
            if slug in self._index["pages"]:
                self._index["pages"][slug]["tags"] = tags

        now = self._now()
        fm_block = "\n".join(
            line if not line.startswith("updated:") else f"updated: {now}"
            for line in fm_block.splitlines()
        )

        if body is not None:
            # Preserve the H1 title line, replace everything after
            title_line = ""
            for line in rest.splitlines():
                if line.startswith("# "):
                    title_line = line
                    break
            rest = f"{title_line}\n\n{body}\n"

        new_content = f"---\n{fm_block}\n---\n{rest}"
        path.write_text(new_content)

        parsed = parse_page(new_content, slug)
        if slug in self._index["pages"]:
            self._index["pages"][slug]["links"] = parsed.links
            self._index["pages"][slug]["updated"] = now
        self._update_backlinks(slug, parsed.links)
        self._save_index()

    def upsert(self, title: str, body: str, tags: list[str] | None = None) -> str:
        """Create page if it doesn't exist, otherwise update it."""
        slug = slugify(title)
        if self._page_path(slug).exists():
            self.update(slug, body=body, tags=tags)
            return slug
        return self.create(title, body, tags)

    def delete(self, slug: str) -> None:
        path = self._page_path(slug)
        if not path.exists():
            raise FileNotFoundError(f"Wiki page '{slug}' not found.")
        path.unlink()
        self._index["pages"].pop(slug, None)
        self._index["backlinks"].pop(slug, None)
        for sources in self._index["backlinks"].values():
            if slug in sources:
                sources.remove(slug)
        self._save_index()

    def search(self, query: str) -> list[dict]:
        """Full-text search across all pages; return ranked results."""
        query_lower = query.lower()
        results = []
        for slug, meta in self._index["pages"].items():
            score = 0
            if query_lower in meta["title"].lower():
                score += 10
            for tag in meta.get("tags", []):
                if query_lower in tag.lower():
                    score += 5
            if score == 0:
                path = self._page_path(slug)
                if path.exists() and query_lower in path.read_text().lower():
                    score = 1
            if score > 0:
                results.append({**meta, "slug": slug, "score": score})
        return sorted(results, key=lambda x: x["score"], reverse=True)

    def list_pages(self) -> list[dict]:
        return [{"slug": s, **m} for s, m in self._index["pages"].items()]

    def backlinks(self, slug: str) -> list[str]:
        return self._index["backlinks"].get(slug, [])

    def exists(self, slug: str) -> bool:
        return self._page_path(slug).exists()

    def stats(self) -> dict:
        return {
            "total_pages": len(self._index["pages"]),
            "total_links": sum(len(m["links"]) for m in self._index["pages"].values()),
        }
