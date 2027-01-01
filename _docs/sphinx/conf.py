"""Sphinx configuration for the liquipydia documentation."""

# Standard library
from typing import Any

# Third-party
from sphinx.application import Sphinx

# -- Project information -----------------------------------------------------

project = "liquipydia"
author = "Dylan Monfret"
# Sphinx replaces %Y with the build year
# noinspection PyShadowingBuiltins
copyright = "2026-%Y, Dylan Monfret @Dyl-M"

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",
    "sphinx_autodoc_typehints",
    "sphinx_copybutton",
    "myst_parser",
]

templates_path = ["_templates"]

# -- Options for autodoc -----------------------------------------------------

autodoc_member_order = "bysource"
autodoc_default_options = {
    "members": True,
    "undoc-members": False,
    "show-inheritance": True,
}
autodoc_typehints = "signature"
autodoc_class_signature = "separated"

# -- Options for Napoleon (Google-style docstrings) --------------------------

napoleon_google_docstring = True
napoleon_numpy_docstring = False

# -- Options for sphinx-autodoc-typehints ------------------------------------

typehints_defaults = "braces"
always_use_bars_union = True

# -- Options for MyST (Markdown support) -------------------------------------

myst_enable_extensions = [
    "colon_fence",
    "deflist",
]

# -- Options for intersphinx -------------------------------------------------

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}

# -- Options for HTML output -------------------------------------------------

html_theme = "furo"
html_title = "liquipydia"
html_static_path = ["_static"]

html_theme_options = {
    "source_repository": "https://github.com/Dyl-M/liquipydia",
    "source_branch": "main",
    "source_directory": "_docs/sphinx/",
    "light_css_variables": {
        "color-brand-primary": "#072B4B",
        "color-brand-content": "#0A3D6B",
        "color-sidebar-brand-text": "#072B4B",
        "color-sidebar-link-text--top-level": "#072B4B",
        "color-link": "#0A3D6B",
        "color-link--hover": "#072B4B",
    },
    "dark_css_variables": {
        "color-brand-primary": "#5BA3D9",
        "color-brand-content": "#7BB8E3",
        "color-sidebar-brand-text": "#5BA3D9",
        "color-sidebar-link-text--top-level": "#5BA3D9",
        "color-link": "#7BB8E3",
        "color-link--hover": "#5BA3D9",
    },
}

html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/scroll-end.html",
    ],
}

# -- Source file suffixes ----------------------------------------------------

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

# -- Build hooks -------------------------------------------------------------

_FAVICONS = {
    "_static/database-search.svg": "",
    "_static/database-search-dark.svg": ' media="(prefers-color-scheme: dark)"',
}


def _add_favicons(_app: Sphinx, _pagename: str, _templatename: str, context: dict[str, Any], _doctree: object) -> None:
    """Add the favicon links, the dark one last so it wins when the browser prefers a dark color scheme."""
    for path, media in _FAVICONS.items():
        link = f'<link rel="icon" type="image/svg+xml" href="{context["pathto"](path, 1)}"{media}>'
        context["metatags"] = context.get("metatags", "") + link


def setup(app: Sphinx) -> None:
    """Register the documentation build hooks."""
    app.connect("html-page-context", _add_favicons)
