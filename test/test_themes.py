from importlib.metadata import entry_points
from pathlib import Path

import pytest

from pygments.styles import get_style_by_name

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
