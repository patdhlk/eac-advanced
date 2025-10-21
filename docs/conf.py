# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "eac-advanced"
copyright = "2025, patdhlk"
author = "patdhlk"
version = "1.0.0"
release = "1.0.0"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx_needs",
    "sphinx.ext.autodoc",
    "sphinx.ext.viewcode",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",

]

templates_path = ["_templates"]
exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
    "README.md",
    "stylesheets",
    "**/*.md",
]

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "furo"
html_static_path = ["_static"]

# -- Intersphinx Configuration -----------------------------------------------
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}

# -- HTML Theme Options ------------------------------------------------------
html_theme_options = {
    "sidebar_hide_name": True,
    "top_of_page_buttons": ["view", "edit"],
    "source_repository": "https://github.com/patdhlk/eac-advanced/",
    "source_branch": "main",
    "source_directory": "docs/",
}

html_context = {
    "display_github": True,
    "github_user": "patdhlk",
    "github_repo": "eac-advanced",
    "github_version": "main",
    "conf_py_path": "/docs/",
}

html_logo = None
html_favicon = None

# Social links
html_show_sourcelink = True
html_show_sphinx = False

# Custom CSS
html_css_files = [
    "extra.css",
]

needs_from_toml = "ubproject.toml"      
