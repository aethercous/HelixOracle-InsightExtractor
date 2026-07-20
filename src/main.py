from __future__ import annotations
import json
from pathlib import Path
import typer
from rich import print
from .oracle import extract_insights
from .reader import chunk, read_document

app = typer.Typer()

@app.command()
def extract(path: Path, out: Path | None = typer.Option(None)):
    text = read_document(path)
    insights = extract_insights(chunk(text))
    payload = json.dumps(insights, indent=2)
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload)
        print(f"[green]Wrote[/green] {out}")
    else:
        print(payload)

if __name__ == "__main__":
    app()
