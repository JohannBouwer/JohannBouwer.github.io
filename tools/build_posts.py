import html
import subprocess
import sys
import tempfile
from pathlib import Path

import nbformat

POSTS = Path(__file__).resolve().parents[1] / "posts"


def build(post):
    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "raw.ipynb"
        subprocess.run(
            [sys.executable, "-m", "marimo", "export", "ipynb", str(post / "notebook.py"),
             "-o", str(raw), "--include-outputs", "--sort", "top-down"],
            check=True,
        )
        nb = nbformat.read(raw, 4)
    for cell in nb.cells:
        if "remove-input" in cell.metadata.get("tags", []):
            cell.source = "#| echo: false\n" + cell.source
        for output in cell.get("outputs", []):
            if "<marimo-" in html.unescape(str(output.get("data", ""))):
                sys.exit(f"{post.name}: this cell is interactive and can't go in a static post:\n{cell.source}")
    header = "---\n" + (post / "post.yml").read_text(encoding="utf-8").strip() + "\n---"
    nb.cells.insert(0, nbformat.v4.new_raw_cell(header))
    nbformat.write(nb, post / "index.ipynb")


for slug in sys.argv[1:] or [p.parent.name for p in sorted(POSTS.glob("*/notebook.py"))]:
    build(POSTS / slug)
