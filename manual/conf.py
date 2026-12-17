"""Sphinx configuration for the BAGH 1.0 manual (built on Read the Docs)."""

project = "BAGH"
author = "BAGH developers"
copyright = "2026, BAGH developers. Manual licensed under CC BY 4.0"
release = "1.0.0.dev0"

extensions = [
    "myst_parser",       # write pages in Markdown
    "sphinx.ext.mathjax",
]
myst_enable_extensions = ["dollarmath", "amsmath", "colon_fence", "deflist"]
myst_heading_anchors = 3  # links to sections: page.md#heading-slug
source_suffix = {".md": "markdown"}
exclude_patterns = ["_build", "methods/_template.md", "conf.py"]

html_theme = "sphinx_rtd_theme"
html_title = "BAGH 1.0 Manual"
# sphinx_rtd_theme keeps table cells on one line: wide tables then hide their right-hand
# columns behind a scroll bar. custom.css lets cells wrap.
html_static_path = ["_static"]
html_css_files = ["custom.css"]
