# Configuration file for the Sphinx documentation builder.

import os
import sys
import time

# Make the local Sphinx extensions in docs/source/_ext importable.
sys.path.insert(0, os.path.abspath("_ext"))

project = "Jupyter AI"
copyright = f"© 2023–{time.localtime().tm_year}, Project Jupyter"
author = "Project Jupyter"
html_title = "Jupyter AI"

# -- General configuration ---------------------------------------------------

extensions = [
    "myst_parser",
    "sphinx_design",
    "sphinx_tabs.tabs",
    "sphinx_copybutton",
    # Renders {mermaid} directives (e.g. the subpackage dependency graph in the
    # contributor release docs).
    "sphinxcontrib.mermaid",
    # Aggregates each subpackage's docs/source/{contributors,developers}/ from
    # its submodule under submodules/<repo>/ into this build. See
    # docs/source/_ext/subpackage_docs.py.
    "subpackage_docs",
    # Enables auto-generated API reference in subpackage docs: bundles
    # autodoc + napoleon + linkcode + autodoc_pydantic and wires up a
    # manifest-driven GitHub linkcode_resolve. See _ext/autodoc_subpackages.py.
    "autodoc_subpackages",
]
myst_enable_extensions = ["colon_fence"]

# Size diagrams to their content instead of a fixed 500px height.
mermaid_height = "auto"

templates_path = ["_templates"]
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------

html_theme = "shibuya"
html_static_path = ["_static"]

html_css_files = [
    "css/custom.css",
]

html_logo = "_static/jupyter_logo.png"

html_theme_options = {
    "accent_color": "orange",
    "github_url": "https://github.com/jupyterlab/jupyter-ai",
    # The announcement is injected on every page as raw HTML (not run through
    # Sphinx's link resolver), so a relative path can't work — it would resolve
    # differently per page depth. Use an absolute URL, pinned to /en/stable so it
    # tracks the latest released docs rather than /en/latest (unreleased main).
    "announcement": (
        "Jupyter AI v3.2.0 is now released! 🎉 "
        '<a href="https://jupyter-ai.readthedocs.io/en/stable/releases/v3.2.0.html">'
        "See the release notes</a>."
    ),
    "nav_links": [
        {
            "title": "Get Started",
            "url": "getting-started",
        },
        {
            "title": "User Guide",
            "url": "users/index",
            "children": [
                {
                    "title": "Terminal coding agents",
                    "url": "users/terminal-agents/index",
                    "summary": "Use Claude Code, Codex, and other agents with JupyterLab",
                },
                {
                    "title": "Agent chat",
                    "url": "users/chat/index",
                    "summary": "Chat with agents in a JupyterLab side panel",
                },
                {
                    "title": "In the browser",
                    "url": "users/browser/index",
                    "summary": "Jupyternaut in your browser tab, also in JupyterLite",
                },
                {
                    "title": "Magic commands",
                    "url": "users/magic_commands/index",
                    "summary": "Prompt a model from a notebook cell",
                },
            ],
        },
        {
            "title": "Contributors",
            "url": "contributors/index",
        },
        {
            "title": "Developers",
            "url": "developers/index",
        },
        {
            "title": "Changelog",
            "url": "changelog",
        },
        {
            "title": "About",
            "url": "about",
        },
    ],
}


def setup(app):
    # Enable Plausible.io stats
    app.add_js_file(
        "https://plausible.io/js/pa-UHxbx3cCjgiU99DP3Pn5X.js", loading_method="async"
    )
    app.add_js_file(
        filename=None,
        body="window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};plausible.init({hashBasedRouting:true})",
    )
