# This script generates the theme documentation from the style.py definitions:
#
# - the README, screenshot and color swatches of each theme
# - the lists of themes in the main README
# - the theme dropdown in the demo page
#
# Use --check to verify that the generated text is up to date, without writing.

import logging
import re
import string
import sys

from argparse import ArgumentParser
from importlib import import_module
from inspect import getdoc
from pathlib import Path

from pygments.style import Style

from a11y_pygments.utils.utils import find_all_themes_packages, load_style
from a11y_pygments.utils.wcag_contrast import (
    contrast_ratio,
    get_wcag_level_large_text,
    get_wcag_level_normal_text,
    hex_to_rgb01,
    hexstr_without_hash,
)

HERE = Path(__file__).parent
REPO = HERE.parent
THEMES_URL = (
    "https://github.com/Quansight-Labs/accessible-pygments/tree/main/a11y_pygments"
)

# TODO fix this hack later when restructuring the repo
sys.path.append(str(REPO / "test"))
from render_html import outdir as html_outdir
from render_html import render_html

log = logging.getLogger(__name__)


def markdown_table(rows: list[list[str]]) -> str:
    """Pretty format a table as Markdown

    Formatting features: header, separator, body and equal-spaced columns.

    >>> print(markdown_table([["a","b"],["foo","bar"]]))
    | a   | b   |
    | --- | --- |
    | foo | bar |
    """

    # Calculate the maximum width of each column
    column_widths = [max(len(cell) for cell in column) for column in zip(*rows)]

    # Create lines of the Markdown table from each data row
    lines = []
    for row in rows:
        lines.append(
            "| "
            # Pad each cell to the column width
            + " | ".join(cell.ljust(width) for cell, width in zip(row, column_widths))
            + " |"
        )

    # Create the separator row line, matching each cell to the column width
    separator = "| " + " | ".join("-" * width for width in column_widths) + " |"

    # Insert the separator row between the header and body rows
    lines.insert(1, separator)

    # Join together the lines as a single string with newline characters between them
    return "\n".join(lines)


def hexstr_to_rgb(hex_string: str) -> tuple[int, int, int]:
    hex_string = hex_string.lstrip("#")
    r = int(hex_string[0:2], 16)
    g = int(hex_string[2:4], 16)
    b = int(hex_string[4:6], 16)
    return (r, g, b)


def make_square_png(hex_color: str, path_tpl):
    """Create a color swatch, unless there is already one for that color"""
    assert hex_color.startswith("#")
    filename = path_tpl.format(rrggbb=hex_color[1:])
    if Path(filename).exists():
        return

    from PIL import Image

    width, height = 20, 20

    rgb_color = hexstr_to_rgb(hex_color)

    image = Image.new("RGB", (width, height), rgb_color)
    print("Creating", filename)
    image.save(filename)


def contrast_markdown_table(
    color_cls: type,
    background_color: str,
    img_tpl="../../a11y_pygments/assets/{rrggbb}.png",
) -> tuple[str, set[str]]:
    """Create Markdown table of contrast ratios and WCAG ratings for foreground colors against background color

    Args:
        color_cls (class object): A mapping of color names to six-value hex CSS color
            strings. The mapping comes from a class named Colors defined in
            <theme-name>/style.py.
        background_color (str): Theme default background color for code blocks
            in six-value #RRGGBB hex format. For example, white would be "#ffffff"
            (case insensitive).
    """

    # Start table
    rows = [["Color", "Hex", "Ratio", "Normal text", "Large text"]]

    # Keep track of colors already seen so we do not duplicate rows in the table
    unique_colors = set()

    # Iterate through Color class properties
    for key in vars(color_cls):
        value = getattr(color_cls, key)
        if (
            not callable(value)
            and not key.startswith("__")
            and value not in unique_colors
        ):
            # Keep track of color values we have already seen
            unique_colors.add(value)

            # Calculate contrast
            contrast = contrast_ratio(
                hex_to_rgb01(value), hex_to_rgb01(background_color)
            )
            rrggbb = hexstr_without_hash(value).lower()
            img_url = img_tpl.format(rrggbb=rrggbb)

            # Add row to table
            rows.append(
                [
                    # Color
                    f"![#{rrggbb}]({img_url})",
                    # Hex
                    f"`#{rrggbb}`",
                    # Ratio
                    f"{round(contrast, 1)} : 1",
                    # Normal text
                    get_wcag_level_normal_text(contrast),
                    # Large text
                    get_wcag_level_large_text(contrast),
                ]
            )

    # Format table as Markdown
    return markdown_table(rows), unique_colors


def lowest_contrast(style: type[Style]) -> float:
    """Find the lowest text contrast in a style, on its default background"""
    ratios = []
    for _, token in style:
        if token["color"]:
            background = f"#{token['bgcolor']}" if token["bgcolor"] else None
            ratios.append(
                contrast_ratio(
                    hex_to_rgb01(f"#{token['color']}"),
                    hex_to_rgb01(background or style.background_color),
                )
            )
    return min(ratios)


def replace_block(text: str, name: str, content: str) -> str:
    """Replace the text between the start and end markers of a generated block"""
    pattern = rf"(<!-- {name}:start.*?-->\n).*?([ ]*<!-- {name}:end -->)"
    text, count = re.subn(
        pattern, lambda m: m[1] + content + m[2], text, flags=re.DOTALL
    )
    if count != 1:
        raise ValueError(f"Expected one {name!r} block, found {count}")
    return text


def render_main_readme(text: str, themes: list[str]) -> str:
    """Fill the lists of AAA and AA themes, from the contrast of each theme"""
    lists = {"AAA": [], "AA": []}
    for theme in themes:
        name = theme.replace("_", "-")
        contrast = lowest_contrast(load_style(theme))
        level = get_wcag_level_normal_text(contrast)
        if not level:
            raise ValueError(f"{name} does not meet WCAG AA: {contrast:.2f} : 1")
        # Notes after the link are written by hand, so keep them
        note = re.search(rf"^- \[`{name}`\]\(\S+\)(.*)$", text, flags=re.MULTILINE)
        lists[level].append(
            f"- [`{name}`]({THEMES_URL}/{theme}){note[1] if note else ''}"
        )

    for level, lines in lists.items():
        block = "\n" + "\n".join(lines) + "\n\n"
        text = replace_block(text, f"themes-{level.lower()}", block)
    return text


def render_demo_page(text: str, themes: list[str]) -> str:
    """Fill the theme dropdown of the demo page"""
    options = [
        f"        <option>{theme.replace('_', '-')}</option>\n" for theme in themes
    ]
    return replace_block(text, "themes", "".join(options))


def render_theme_readme(theme: str) -> tuple[str, set[str]]:
    """Given a theme module name, return its README and the colors it shows"""

    # Get the theme colors
    theme_style_module = import_module(f"a11y_pygments.{theme}.style")
    color_cls = theme_style_module.Colors  # access to foreground colors
    style = load_style(theme)  # access to docstring, background and highlight colors

    table, colors = contrast_markdown_table(color_cls, style.background_color)
    template = string.Template((HERE / "templates" / "theme_readme.md").read_text())
    readme = template.substitute(
        theme=theme.replace("_", "-"),
        theme_title=theme.replace("_", " ").title(),
        theme_docstring=getdoc(style),
        background_hex=hexstr_without_hash(style.background_color),
        highlight_hex=hexstr_without_hash(style.highlight_color),
        contrast_table=table,
    )
    return readme, colors


def render_text_files(themes: list[str], all_themes: list[str]) -> dict[Path, str]:
    """Generate the content of every text file, without writing it"""
    main_readme = REPO / "README.md"
    demo_page = REPO / "docs" / "index.html"
    files = {
        REPO / "a11y_pygments" / theme / "README.md": render_theme_readme(theme)[0]
        for theme in themes
    }
    files[main_readme] = render_main_readme(main_readme.read_text(), all_themes)
    files[demo_page] = render_demo_page(demo_page.read_text(), all_themes)
    return files


def update_images(theme: str):
    """Given a theme module name, update its screenshot and color swatches"""
    # Only needed here, so that --check works without a browser
    from playwright.sync_api import sync_playwright

    theme_kebab_case = theme.replace("_", "-")
    images_dir = REPO / "a11y_pygments" / theme / "images"
    images_dir.mkdir(exist_ok=True)

    # Take a screenshot of the theme applied to a sample bash script
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 620, "height": 720})
        bash_sample_rendered_html = html_outdir / theme_kebab_case / "bash.html"
        page.goto(bash_sample_rendered_html.absolute().as_uri())
        page.screenshot(path=images_dir / f"{theme_kebab_case}.png")
        browser.close()

    for color in render_theme_readme(theme)[1]:
        rrggbb = hexstr_without_hash(color).lower()
        make_square_png(
            "#" + rrggbb, path_tpl=str(REPO / "a11y_pygments/assets/{rrggbb}.png")
        )


# You can either update one theme at a time or all of them at once
if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO, format="%(levelname)s %(name)s: %(message)s"
    )
    parser = ArgumentParser(
        prog="update_theme_docs",
        description="Updates the generated theme docs in the accessible-pygments repo",
    )
    parser.add_argument(
        "themes", nargs="*", help="Themes to update (example: a11y_dark)"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if any generated text is out of date, without changing it",
    )
    args = parser.parse_args()

    # Check that each theme provided on the command line is a known theme. If
    # not, error and exit immediately
    all_themes = find_all_themes_packages()
    for i, theme in enumerate(args.themes):
        if "-" in theme:
            log.info("Converting to snake_case: %s", theme)
            args.themes[i] = theme = theme.replace("-", "_")
        assert theme in all_themes, f"Theme {theme} not found"

    # Update themes provided or, if none provided, update all themes in the repo
    themes = args.themes or all_themes
    files = render_text_files(themes, all_themes)

    if args.check:
        stale = [
            path
            for path, text in files.items()
            if not path.exists() or path.read_text() != text
        ]
        for path in stale:
            print("Out of date:", path.relative_to(REPO))
        if stale:
            sys.exit("Run `hatch run dev:update_theme_docs` and commit the changes")
        print("The theme docs are up to date")
        sys.exit()

    for path, text in files.items():
        log.info("Updating %s", path)
        path.write_text(text)
    render_html(theme.replace("_", "-") for theme in themes)
    for theme in themes:
        update_images(theme)
