"""
Script to create individual HTML samples for each of the themes in accessible-pygments.

Usage::

    python scripts/render_html.py
"""

import logging
import os

from pathlib import Path

from pygments import highlight as pygments_highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

from theme_utils import get_themes_names, load_style

# List of available language examples
languages = {
    "python": "py",
    "javascript": "js",
    "bash": "bash",
    "html": "html",
    "css": "css",
    "markdown": "md",
    "diff": "diff",
}

# Setting directories
HERE = Path(__file__).parent
outdir = HERE.parent / "docs" / "_build"


def render_html(themes: list, languages=languages, outdir=outdir):
    """Generate rendered HTML sample of the themes for the specified languages.

    Args:
        themes (list): list of registered themes.
        languages (dict, optional): Dict containing the languages samples to render.
            Defaults to languages.
        outdir (pathlib.Path, optional): Directory to save the rendered HTML files to.
            Defaults to outdir.
    """

    if not outdir.exists():
        os.mkdir(outdir)

    for theme in themes:
        theme_outdir = outdir / theme
        if not theme_outdir.exists():
            os.mkdir(theme_outdir)

        style = load_style(theme)
        # ref: https://pygments.org/docs/formatters/#HtmlFormatter
        formatter = HtmlFormatter(style=style, full=True, hl_lines=[2, 3, 4])

        for language in languages:
            sample_formatter = formatter
            if language == "diff":
                # Diff already marks changed lines; keep its file headers unobscured.
                sample_formatter = HtmlFormatter(style=style, full=True)
            ext = languages[language]
            name = HERE / "samples" / f"test.{ext}"

            with open(name, "r") as f:
                lines = f.read()

            lexer = get_lexer_by_name(language, stripall=True)
            result = pygments_highlight(lines, lexer, sample_formatter)

            out = theme_outdir / f"{ext}.html"
            with open(out, "w") as f:
                f.write(result)


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO, format="%(levelname)s %(name)s: %(message)s"
    )
    # get names of all themes
    themes = get_themes_names()
    render_html(themes)
