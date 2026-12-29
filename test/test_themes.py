from importlib.metadata import entry_points
from pathlib import Path

import pytest

from pygments.styles import get_style_by_name
from pygments.token import Generic

import a11y_pygments

from a11y_pygments.utils.wcag_contrast import contrast_ratio, hex_to_rgb01

ENTRY_POINTS = {
    entry_point.name: entry_point
    for entry_point in entry_points(group="pygments.styles")
    if entry_point.value.startswith("a11y_pygments.")
}
THEMES = sorted(ENTRY_POINTS)


def test_all_themes_are_registered():
    folders = Path(a11y_pygments.__file__).parent.glob("*/style.py")
    assert THEMES == sorted(path.parent.name.replace("_", "-") for path in folders)


@pytest.mark.parametrize("theme", THEMES)
def test_theme_name_is_not_taken(theme):
    # Pygments prefers its own styles over ours when they have the same name
    assert get_style_by_name(theme) is ENTRY_POINTS[theme].load()


@pytest.mark.parametrize("theme", THEMES)
def test_theme_meets_wcag_aa(theme):
    style = get_style_by_name(theme)

    failures = {}
    for token, rules in style:
        if not rules["color"]:
            continue
        background = (
            f"#{rules['bgcolor']}" if rules["bgcolor"] else style.background_color
        )
        contrast = contrast_ratio(
            hex_to_rgb01(f"#{rules['color']}"), hex_to_rgb01(background)
        )
        if contrast < 4.5:
            failures[str(token)] = round(contrast, 2)

    assert not failures


@pytest.mark.parametrize(
    "theme", ["a11y-high-contrast-light", "a11y-high-contrast-dark"]
)
def test_high_contrast_diff_highlighting(theme):
    style = get_style_by_name(theme)
    tokens = (
        Generic.Deleted,
        Generic.Inserted,
        Generic.Heading,
        Generic.Subheading,
    )
    rules = [style.style_for_token(token) for token in tokens]
    assert all(rule["color"] for rule in rules)
    assert len({rule["color"] for rule in rules}) == len(tokens)
    # Composite translucent line highlights over the theme background.
    highlight_background = hex_to_rgb01(style.highlight_color[:7])
    if len(style.highlight_color) == 9:
        alpha = int(style.highlight_color[7:], 16) / 255
        highlight_background = tuple(
            alpha * highlight + (1 - alpha) * background
            for highlight, background in zip(
                highlight_background, hex_to_rgb01(style.background_color)
            )
        )
    for rule in rules:
        foreground = hex_to_rgb01(f"#{rule['color']}")
        background = hex_to_rgb01(
            f"#{rule['bgcolor']}" if rule["bgcolor"] else style.background_color
        )
        assert contrast_ratio(foreground, background) >= 7
        assert contrast_ratio(foreground, highlight_background) >= 4.5

    # Separate file metadata from hunks with a non-color cue, too.
    assert style.style_for_token(Generic.Heading)["bold"]
    assert not style.style_for_token(Generic.Subheading)["bold"]
