# Sphinx Documentation

This directory contains the Sphinx documentation for eac-advanced.

## Building the Documentation

### Prerequisites

Install the required dependencies:

```bash
# Using uv
uv sync

# Or install documentation dependencies only
pip install -r requirements.txt
```

### Build HTML Documentation

```bash
# Navigate to the docs directory
cd docs

# Build the documentation
make html

# Or using sphinx-build directly
sphinx-build -b html . _build/html
```

### View the Documentation

After building, open `_build/html/index.html` in your web browser:

```bash
# On macOS
open _build/html/index.html

# On Linux
xdg-open _build/html/index.html

# On Windows
start _build/html/index.html
```

### Other Build Formats

```bash
# Build PDF (requires LaTeX)
make latexpdf

# Build EPUB
make epub

# Clean build directory
make clean
```

## Documentation Structure

- `conf.py` - Sphinx configuration file
- `index.rst` - Main documentation index (entry point)
- `**/*.rst` - Documentation content files in reStructuredText format
- `_static/` - Static files (CSS, images, etc.)
- `_templates/` - Custom HTML templates
- `_build/` - Build output directory (git-ignored)

## Format

This documentation is written in reStructuredText (RST), the native format for Sphinx. This provides:

- No additional parser dependencies (no MyST needed)
- Better integration with Sphinx directives
- Cleaner syntax highlighting and code blocks
- Full Sphinx feature support out of the box
