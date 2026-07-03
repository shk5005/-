"""AST-based analysis of Python source files."""

import ast
from pathlib import Path


def analyze_python(path: Path) -> dict:
    """Return node metadata and edges for a Python file."""
    source = path.read_text(errors="replace")
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return _empty(path)

    imports: list[str] = []
    classes: list[dict] = []
    functions: list[dict] = []
    calls: list[str] = []

    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            imports.extend(_collect_imports(node))
        elif isinstance(node, ast.ClassDef):
            classes.append({
                "name": node.name,
                "lineno": node.lineno,
                "bases": [_name(b) for b in node.bases],
                "methods": [m.name for m in node.body if isinstance(m, ast.FunctionDef)],
                "docstring": ast.get_docstring(node) or "",
            })
        elif isinstance(node, ast.FunctionDef) and isinstance(node.col_offset, int):
            if node.col_offset == 0:
                functions.append({
                    "name": node.name,
                    "lineno": node.lineno,
                    "args": [a.arg for a in node.args.args],
                    "docstring": ast.get_docstring(node) or "",
                })
        elif isinstance(node, ast.Call):
            name = _call_name(node)
            if name:
                calls.append(name)

    line_count = source.count("\n") + 1
    return {
        "type": "python",
        "path": str(path),
        "imports": list(set(imports)),
        "classes": classes,
        "functions": functions,
        "calls": list(set(calls)),
        "line_count": line_count,
        "summary": _summarize(path, classes, functions),
    }


def _empty(path: Path) -> dict:
    return {"type": "python", "path": str(path), "imports": [], "classes": [],
            "functions": [], "calls": [], "line_count": 0, "summary": ""}


def _collect_imports(node) -> list[str]:
    if isinstance(node, ast.Import):
        return [alias.name for alias in node.names]
    if isinstance(node, ast.ImportFrom):
        module = node.module or ""
        return [f"{module}.{alias.name}" for alias in node.names]
    return []


def _name(node) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return f"{_name(node.value)}.{node.attr}"
    return ""


def _call_name(node: ast.Call) -> str:
    return _name(node.func)


def _summarize(path: Path, classes: list, functions: list) -> str:
    parts = [f"File: {path.name}"]
    if classes:
        parts.append("Classes: " + ", ".join(c["name"] for c in classes))
    if functions:
        parts.append("Functions: " + ", ".join(f["name"] for f in functions))
    return " | ".join(parts)
