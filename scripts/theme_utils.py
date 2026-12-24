from __future__ import annotations

import logging
import tomllib

from importlib import import_module
from pathlib import Path

from pygments.formatters import HtmlFormatter
from pygments.style import Style
from pygments.token import Text

log = logging.getLogger(__name__)

REPO = Path(__file__).parents[1]


def find_all_themes_packages() -> list[str]:
    """Finds the themes registered as Pygments styles in pyproject.toml.

    This reads pyproject.toml, not the installed metadata, so a new theme is found
    without reinstalling the package.

    Returns:
        themes: list of theme module names, in the order they are registered
    """
    with open(REPO / "pyproject.toml", "rb") as f:
        entry_points = tomllib.load(f)["project"]["entry-points"]["pygments.styles"]

    for name, target in entry_points.items():
        expected = f"a11y_pygments.{name.replace('-', '_')}.style:Theme"
        if target != expected:
            raise ValueError(f"Entry point {name} should be {expected!r}")

    themes = [name.replace("-", "_") for name in entry_points]
    folders = {p.parent.name for p in REPO.glob("a11y_pygments/*/style.py")}
    if unregistered := sorted(folders - set(themes)):
        raise ValueError(f"Themes without an entry point: {', '.join(unregistered)}")
    return themes


def load_style(theme: str) -> type[Style]:
    """Import the style class of a theme, given its name or its module name."""
    module = import_module(f"a11y_pygments.{theme.replace('-', '_')}.style")
    return module.Theme


def get_themes_names() -> list[str]:
    """Get themes names from the a11y_pygments package.

    Returns:
        themes: list of themes names
    """
    themes = find_all_themes_packages()
    themes = [x.replace("_", "-") for x in themes]
    log.info(f"Found pygment themes: {themes}")
    return themes


def generate_css(themes: list[str], save_dir: str | Path):
    """Generate a CSS file for each theme, in the css folder of save_dir.

    Args:
        themes (list): list of themes names
        save_dir: directory where the css folder is created
    """
    css_dir = Path(save_dir) / "css"
    css_dir.mkdir(parents=True, exist_ok=True)

    for theme in themes:
        style = load_style(theme)
        formatter = HtmlFormatter(style=style, full=True, hl_lines=[2, 3, 4])
        css = formatter.get_style_defs()
        color = style.style_for_token(Text)["color"]
        css += (
            f"\n.highlight {{ background: {style.background_color}; color: #{color}; }}"
        )
        out = css_dir / f"{theme.replace('-', '_')}-style.css"

        log.info(f"Saving css to {out}")
        out.write_text(css)
