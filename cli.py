"""Command-line interface for LLM Wiki + Graphify."""

import json
import os
import sys
from pathlib import Path

import click
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table
from rich.panel import Panel

console = Console()


# ── helpers ──────────────────────────────────────────────────────────────────

def _wiki(ctx) -> "WikiManager":
    from wiki import WikiManager
    return WikiManager(ctx.obj["wiki_dir"])


def _agent(ctx, verbose=False) -> "WikiGraphAgent":
    from agent import WikiGraphAgent
    return WikiGraphAgent(
        project_dir=ctx.obj["project_dir"],
        wiki_dir=ctx.obj["wiki_dir"],
        graph_dir=ctx.obj["graph_dir"],
        verbose=verbose,
    )


# ── root ─────────────────────────────────────────────────────────────────────

@click.group()
@click.option("--project", "-p", default=".", show_default=True, help="Project root to analyse")
@click.option("--wiki-dir", default="wiki", show_default=True)
@click.option("--graph-dir", default=".graphify", show_default=True)
@click.pass_context
def cli(ctx, project, wiki_dir, graph_dir):
    """LLM Wiki + Graphify: AI-powered knowledge base and code graph."""
    ctx.ensure_object(dict)
    ctx.obj["project_dir"] = project
    ctx.obj["wiki_dir"] = wiki_dir
    ctx.obj["graph_dir"] = graph_dir


# ── graph commands ────────────────────────────────────────────────────────────

@cli.group()
def graph():
    """Knowledge graph commands."""


@graph.command("build")
@click.option("--force", is_flag=True, help="Force rebuild even if graph exists")
@click.pass_context
def graph_build(ctx, force):
    """Scan the project and build the knowledge graph."""
    from graphify import GraphBuilder
    builder = GraphBuilder(ctx.obj["project_dir"], ctx.obj["graph_dir"])
    with console.status("Building knowledge graph..."):
        builder.build(force=force)
    stats = builder.stats()
    console.print(Panel(
        f"[green]Graph built![/green]\n"
        f"Nodes: {stats['nodes']}  |  Edges: {stats['edges']}\n"
        f"By type: " + "  ".join(f"{k}={v}" for k, v in stats["by_type"].items()),
        title="Graphify",
    ))


@graph.command("search")
@click.argument("query")
@click.option("--top", "-k", default=5)
@click.pass_context
def graph_search(ctx, query, top):
    """Search the knowledge graph."""
    from graphify import GraphBuilder, GraphQuery
    builder = GraphBuilder(ctx.obj["project_dir"], ctx.obj["graph_dir"])
    gq = GraphQuery(builder)
    hits = gq.search(query, top_k=top)
    if not hits:
        console.print("[yellow]No results.[/yellow]")
        return
    t = Table(title=f"Graph search: {query!r}", show_lines=True)
    t.add_column("File", style="cyan")
    t.add_column("Type")
    t.add_column("Score", justify="right")
    t.add_column("Summary")
    for h in hits:
        t.add_row(h["id"], h.get("type", "?"), str(h["score"]), h.get("summary", "")[:80])
    console.print(t)


@graph.command("stats")
@click.pass_context
def graph_stats(ctx):
    """Show graph statistics."""
    from graphify import GraphBuilder
    builder = GraphBuilder(ctx.obj["project_dir"], ctx.obj["graph_dir"])
    try:
        s = builder.stats()
        console.print_json(json.dumps(s))
    except FileNotFoundError:
        console.print("[red]Graph not built. Run: graphify graph build[/red]")


@graph.command("node")
@click.argument("node_id")
@click.pass_context
def graph_node(ctx, node_id):
    """Show metadata for a specific graph node."""
    from graphify import GraphBuilder, GraphQuery
    builder = GraphBuilder(ctx.obj["project_dir"], ctx.obj["graph_dir"])
    gq = GraphQuery(builder)
    node = gq.node(node_id)
    if node is None:
        console.print(f"[red]Node not found: {node_id}[/red]")
        return
    console.print_json(json.dumps(node, indent=2))


# ── wiki commands ─────────────────────────────────────────────────────────────

@cli.group()
def wiki():
    """LLM Wiki commands."""


@wiki.command("list")
@click.pass_context
def wiki_list(ctx):
    """List all wiki pages."""
    w = _wiki(ctx)
    pages = w.list_pages()
    if not pages:
        console.print("[yellow]No wiki pages yet.[/yellow]")
        return
    t = Table(title="LLM Wiki Pages", show_lines=True)
    t.add_column("Slug", style="cyan")
    t.add_column("Title")
    t.add_column("Tags")
    t.add_column("Links", justify="right")
    for p in pages:
        t.add_row(p["slug"], p["title"],
                  ", ".join(p.get("tags", [])),
                  str(len(p.get("links", []))))
    console.print(t)
    stats = w.stats()
    console.print(f"[dim]Total: {stats['total_pages']} pages, {stats['total_links']} links[/dim]")


@wiki.command("read")
@click.argument("slug")
@click.option("--render", is_flag=True, help="Render wiki-links as markdown links")
@click.pass_context
def wiki_read(ctx, slug, render):
    """Read a wiki page."""
    w = _wiki(ctx)
    try:
        content = w.read(slug, render_links=render)
        console.print(Markdown(content))
    except FileNotFoundError as e:
        console.print(f"[red]{e}[/red]")


@wiki.command("new")
@click.argument("title")
@click.option("--tags", "-t", multiple=True)
@click.pass_context
def wiki_new(ctx, title, tags):
    """Create a new wiki page (opens $EDITOR)."""
    import tempfile, subprocess
    w = _wiki(ctx)
    template = f"# {title}\n\nWrite your content here. Use [[wiki-links]] to connect pages.\n"
    with tempfile.NamedTemporaryFile(suffix=".md", mode="w", delete=False) as f:
        f.write(template)
        tmppath = f.name
    editor = os.environ.get("EDITOR", "nano")
    subprocess.call([editor, tmppath])
    body = Path(tmppath).read_text()
    # Strip the H1 line since create() adds it
    lines = body.splitlines()
    body_without_title = "\n".join(l for l in lines if not l.startswith("# "))
    slug = w.create(title, body_without_title.strip(), list(tags))
    console.print(f"[green]Created:[/green] {slug}")


@wiki.command("search")
@click.argument("query")
@click.pass_context
def wiki_search(ctx, query):
    """Search wiki pages."""
    w = _wiki(ctx)
    results = w.search(query)
    if not results:
        console.print("[yellow]No results.[/yellow]")
        return
    t = Table(title=f"Wiki search: {query!r}")
    t.add_column("Slug", style="cyan")
    t.add_column("Title")
    t.add_column("Tags")
    t.add_column("Score", justify="right")
    for r in results:
        t.add_row(r["slug"], r["title"], ", ".join(r.get("tags", [])), str(r["score"]))
    console.print(t)


@wiki.command("delete")
@click.argument("slug")
@click.confirmation_option(prompt="Are you sure?")
@click.pass_context
def wiki_delete(ctx, slug):
    """Delete a wiki page."""
    w = _wiki(ctx)
    try:
        w.delete(slug)
        console.print(f"[green]Deleted:[/green] {slug}")
    except FileNotFoundError as e:
        console.print(f"[red]{e}[/red]")


# ── ask command ───────────────────────────────────────────────────────────────

@cli.command()
@click.argument("question", nargs=-1, required=False)
@click.option("--verbose", "-v", is_flag=True)
@click.pass_context
def ask(ctx, question, verbose):
    """Ask the AI agent a question about the project (uses graph + wiki)."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        console.print("[red]ANTHROPIC_API_KEY environment variable not set.[/red]")
        sys.exit(1)

    if question:
        q = " ".join(question)
    else:
        q = click.prompt("Question")

    agent = _agent(ctx, verbose=verbose)

    # Auto-build graph if not present
    graph_path = Path(ctx.obj["graph_dir"]) / "graph.json"
    if not graph_path.exists():
        console.print("[dim]Graph not found — building...[/dim]")
        with console.status("Building knowledge graph..."):
            agent.build_graph()

    with console.status("Thinking..."):
        answer = agent.ask(q)

    console.print(Panel(Markdown(answer), title="[bold cyan]Answer[/bold cyan]", border_style="cyan"))


# ── chat command ──────────────────────────────────────────────────────────────

@cli.command()
@click.option("--verbose", "-v", is_flag=True)
@click.pass_context
def chat(ctx, verbose):
    """Interactive chat session with the AI agent."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        console.print("[red]ANTHROPIC_API_KEY environment variable not set.[/red]")
        sys.exit(1)

    agent = _agent(ctx, verbose=verbose)

    graph_path = Path(ctx.obj["graph_dir"]) / "graph.json"
    if not graph_path.exists():
        console.print("[dim]Graph not found — building...[/dim]")
        with console.status("Building knowledge graph..."):
            agent.build_graph()

    console.print(Panel(
        "[bold]LLM Wiki + Graphify Chat[/bold]\n"
        "Ask anything about your project. Type [cyan]exit[/cyan] or [cyan]quit[/cyan] to stop.\n"
        "Type [cyan]/reset[/cyan] to clear conversation history.",
        border_style="blue",
    ))

    while True:
        try:
            question = click.prompt("\n[You]", prompt_suffix=" ")
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]Goodbye.[/dim]")
            break

        if question.lower() in ("exit", "quit"):
            break
        if question.strip() == "/reset":
            agent.reset()
            console.print("[dim]Conversation reset.[/dim]")
            continue
        if not question.strip():
            continue

        with console.status("Thinking..."):
            answer = agent.ask(question)

        console.print(Panel(Markdown(answer), title="[bold cyan]Assistant[/bold cyan]", border_style="cyan"))


if __name__ == "__main__":
    cli()
