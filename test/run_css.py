"""
Script to generate the css files for the themes in accessible-pygments.

Usage::

    python test/run_css.py
"""

import argparse
import logging

from pathlib import Path

from a11y_pygments.utils.utils import generate_css, get_themes_names

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO, format="%(levelname)s %(name)s: %(message)s"
    )
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--save-dir",
        type=str,
        default="",
        help="Directory to save the css files",
        required=True,
    )
    args = parser.parse_args()

    save_dir = Path(args.save_dir).resolve()
    logger = logging.getLogger(__name__)
    logger.info("Saving css files to %r", save_dir)

    themes = get_themes_names()
    generate_css(themes, args.save_dir)
