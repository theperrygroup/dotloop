"""Sphinx configuration for building the Dotloop documentation.

This configuration enables Markdown support via MyST and points the
root document to the repository's Markdown README in this directory.
"""

from __future__ import annotations

import os
import sys
from datetime import datetime

# Ensure project package is importable if needed
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# Project information
project = "Dotloop Python API Wrapper"
author = "The Perry Group"
copyright = f"{datetime.now().year}, {author}"

try:
    import dotloop as _dotloop

    release = getattr(_dotloop, "__version__", "0.0.0")
    version = release
except Exception:
    release = version = "0.0.0"


# General configuration
extensions = [
    "myst_parser",
    "sphinx.ext.napoleon",
]

# Support Markdown via MyST
source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

# Use the Markdown README in this directory as the root document
root_doc = "README"
master_doc = "README"

exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]


# Options for HTML output
html_theme = "sphinx_rtd_theme"
html_static_path: list[str] = []


# Napoleon settings for Google-style docstrings
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = False
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = False
napoleon_use_admonition_for_examples = False
napoleon_use_admonition_for_notes = False
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True
