"""Export the dag-mmm app into its post: python tools/build_dag_app.py [path to dag-mmm]"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

from marimo._templates import _replace_asset_urls, get_default_asset_url

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "dag-mmm"
TARGET = ROOT / "posts" / "draw-your-marketing-dag" / "app"
# Inside the post, the app's own back link would open the home page in the frame.
IN_POST = """
<script>if (self !== top) document.documentElement.classList.add("in-post");</script>
<style>.in-post a.back { display: none; }</style>
"""

with tempfile.TemporaryDirectory() as tmp:
    source, out = Path(tmp) / "source", Path(tmp) / "out"
    source.mkdir()
    for path in [*SOURCE.glob("*.py"), SOURCE / "app.css", SOURCE / "loading.html"]:
        shutil.copy(path, source)
    with (source / "loading.html").open("a", encoding="utf-8") as file:
        file.write(IN_POST)
    # mediator.py can't be fetched from the post, so write its text into the app.
    app, mediator = source / "app.py", (source / "mediator.py").read_text(encoding="utf-8")
    code, found = re.subn(
        r'    _path = mo\.notebook_location\(\) / "mediator\.py"\n.*?(?=    return \(mediator_source,\))',
        lambda _: f"    mediator_source = {mediator!r}\n", app.read_text(encoding="utf-8"), flags=re.DOTALL,
    )
    if found != 1:
        sys.exit("app.py loads mediator.py in a new way, so update this script.")
    app.write_text(code, encoding="utf-8")
    subprocess.run(
        [sys.executable, "-m", "marimo", "export", "html-wasm", "app.py", "-o", str(out),
         "--mode", "run", "--no-sandbox"],
        check=True, cwd=source,
    )
    # marimo's own files are 24 MB, so load them from its CDN instead of committing them.
    page = _replace_asset_urls((out / "index.html").read_text(encoding="utf-8"), get_default_asset_url())
    # The page finds the app's own modules relative to marimo's files, so point it back to this folder.
    here = 'new URL("public/wheels/", document.baseURI).href'
    relative = "../public/wheels/"
    encoded = quote(relative, safe="")
    if relative not in page or encoded not in page:
        sys.exit("The exported page has changed, so its module links can't be fixed.")
    # Quarto's preview server can't find file names with an encoded plus sign.
    page = page.replace("%2Bmarimo", "+marimo").replace("%252Bmarimo", "%2Bmarimo")
    page = page.replace(relative, f'" + {here} + "')
    page = page.replace("</marimo-code>", f"""</marimo-code>
<script>
  for (const code of document.querySelectorAll("marimo-code"))
    code.textContent = code.textContent.replaceAll("{encoded}", encodeURIComponent({here}));
</script>""")
    if TARGET.exists():
        shutil.rmtree(TARGET)
    shutil.copytree(out / "public", TARGET / "public")
    (TARGET / "index.html").write_text(page, encoding="utf-8", newline="\n")
