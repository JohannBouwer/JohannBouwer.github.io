# johannbouwer.github.io

Quarto blog with marimo notebooks as posts.

Setup: `uv sync`. If `quarto-cli` fails to build on Windows, the paths are too long:
set `UV_CACHE_DIR` to a short folder such as `C:\Users\<you>\.uvc` and retry.

## Add a post

1. Copy the notebook to `posts/<slug>/notebook.py`.
2. Create `posts/<slug>/post.yml` with `title`, `description`, `date`, `categories` and `image`.
3. Add the notebook's dependencies: `uv add <package>`.
4. Build it: `uv run python tools/build_posts.py <slug>`. Leave out the slug to build all posts.

Edit only `notebook.py` and `post.yml`. `index.ipynb` is generated, but commit it.
Hide a cell's code in marimo to leave the code out of the post. Interactive cells stop the build.

## The DAG app

The app in `posts/draw-your-marketing-dag/app` is generated from the `dag-mmm` repo.
After changing it there, run `uv run python tools/build_dag_app.py ../dag-mmm`.

## Preview

`uv run quarto preview`

## Publish

Commit and push to `main`. GitHub Actions renders the site and deploys it.
It never runs the notebooks, so rebuild a post before you commit it.
