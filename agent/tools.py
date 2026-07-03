"""Tool definitions passed to Claude's API (tool_use feature)."""

TOOLS: list[dict] = [
    {
        "name": "graph_search",
        "description": (
            "Search the knowledge graph by keyword. Returns structured summaries of relevant files, "
            "classes, and functions WITHOUT reading full file contents. Use this first to locate "
            "relevant nodes before reading raw files."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search terms (e.g. 'authentication', 'UserManager', 'login')"},
                "top_k": {"type": "integer", "description": "Max results to return (default 5)", "default": 5},
            },
            "required": ["query"],
        },
    },
    {
        "name": "graph_node",
        "description": "Get detailed metadata for a specific graph node (file) by its ID (relative path).",
        "input_schema": {
            "type": "object",
            "properties": {
                "node_id": {"type": "string", "description": "Node ID as returned by graph_search (e.g. 'src/auth.py')"},
            },
            "required": ["node_id"],
        },
    },
    {
        "name": "graph_neighbors",
        "description": "Get the direct neighbors (imports, calls, inherits) of a node in the graph.",
        "input_schema": {
            "type": "object",
            "properties": {
                "node_id": {"type": "string"},
            },
            "required": ["node_id"],
        },
    },
    {
        "name": "find_symbol",
        "description": "Find which file(s) define a given class or function by name.",
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Class or function name to locate"},
            },
            "required": ["name"],
        },
    },
    {
        "name": "read_file",
        "description": (
            "Read the raw content of a file. Use this only after graph_search has identified the "
            "file as relevant — avoids reading irrelevant files."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Relative file path from the project root"},
                "lines": {
                    "type": "object",
                    "description": "Optional line range {start, end} to read a slice",
                    "properties": {
                        "start": {"type": "integer"},
                        "end": {"type": "integer"},
                    },
                },
            },
            "required": ["path"],
        },
    },
    {
        "name": "wiki_search",
        "description": "Search the LLM Wiki for existing knowledge about a topic.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Topic or keyword to search"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "wiki_read",
        "description": "Read a specific wiki page by slug.",
        "input_schema": {
            "type": "object",
            "properties": {
                "slug": {"type": "string", "description": "Wiki page slug (e.g. 'python-async')"},
            },
            "required": ["slug"],
        },
    },
    {
        "name": "wiki_upsert",
        "description": (
            "Create or update a wiki page with new knowledge. Use this to persist findings so "
            "future queries benefit from accumulated context. Include [[wiki-links]] to related pages."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "title": {"type": "string", "description": "Page title (used to derive slug)"},
                "body": {"type": "string", "description": "Markdown body; use [[page-name]] for wiki-links"},
                "tags": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Relevant tags for discovery",
                },
            },
            "required": ["title", "body"],
        },
    },
    {
        "name": "wiki_list",
        "description": "List all wiki pages (titles, tags, link counts).",
        "input_schema": {"type": "object", "properties": {}},
    },
]
