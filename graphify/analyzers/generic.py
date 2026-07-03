"""Generic file analysis for unsupported file types."""

from pathlib import Path

TEXT_EXTENSIONS = {".txt", ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".env", ".sh", ".ts", ".js"}


def analyze_generic(path: Path) -> dict:
    try:
        source = path.read_text(errors="replace")
        line_count = source.count("\n") + 1
        preview = source[:300].replace("\n", " ")
    except Exception:
        source = ""
        line_count = 0
        preview = ""

    return {
        "type": "generic",
        "path": str(path),
        "line_count": line_count,
        "summary": f"{path.name} ({path.suffix or 'no ext'}): {line_count} lines | {preview[:80]}",
    }
