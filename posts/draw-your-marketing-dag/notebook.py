import marimo

app = marimo.App(width="medium")


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    This is a small vibe-coded side project that turns a DAG (a drawing of what causes what) into a marketing mix model (MMM). Draw your DAG, and it writes the [PyMC-Marketing](https://www.pymc-marketing.io/) code.

    It runs in your browser and can take up to a minute to load. It only needs the names of your columns, not your data. On a small screen, it's easier to [open it on its own page](app/index.html).

    ::: {.column-page}
    <iframe src="app/index.html" title="App: draw a marketing DAG and get the model code" loading="lazy" allow="clipboard-write" style="display: block; width: 100%; height: 1000px; border: 0; border-radius: 2px; background: #1f2226;"></iframe>
    :::

    You can click the title of a channel to set its priors. You can also copy the DAG as text, ask an AI to change it, and paste the answer back.

    ## A note on mediators

    A mediator is something your ads change, which then changes sales. Say your Meta ads make people search for your brand, and those searches turn into sales. Draw brand searches as a mediator, and Meta gets credit for that path too.

    There are a few limits:

    - **It sits between channels and the target.** A mediator needs a channel before it and the target after it, and it can't point to another mediator.
    - **It trusts your drawing.** If something you left out drives both brand searches and sales, the brand path will be wrong.
    - **A missing arrow counts too.** Without an arrow from Meta to sales, the model assumes that Meta has almost no direct effect.
    - **The mediator path is linear.** It has no saturation, carry-over or interactions, unlike the direct path, which does have saturation and carry-over. If you need those, you can change the `Mediator` class in the downloaded file.

    The code is in [dag-mmm](https://github.com/JohannBouwer/dag-mmm). It's a [marimo](https://marimo.io/) notebook, and the canvas is [pynodewidget](https://pypi.org/project/pynodewidget/).

    Hopefully fun to play around with!
    
    Kind regards,

    Johann Bouwer
    """
    )


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


if __name__ == "__main__":
    app.run()
