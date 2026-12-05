import os, sys
from datetime import date

project = "ENPM818Z Fall 2026"
author = "Z. Kootbally"
copyright = f"{date.today().year}, {author}"
release = "v1.0"

extensions = [
    "myst_parser",
    "sphinx.ext.autosummary",
    "sphinxcontrib.mermaid",
    "sphinx_autodoc_typehints",
    "sphinx_copybutton",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",
    "sphinx_design",
    "sphinx_proof",
    "sphinx.ext.todo",
    "sphinx.ext.mathjax",
    "sphinx.ext.viewcode",
]

plantuml = "https://www.plantuml.com/plantuml/png/"
plantuml_output_format = "png"

# Prerender options for better performance
katex_prerender = True

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}
proof_numbered = {
    "theorem": True,
    "lemma": True,
    "algorithm": True,
    "example": False,
}

todo_include_todos = True

templates_path = ["_templates"]
# ---------------------------------------------------------------------------
# What is published.
#
# L1 to L8 are published in full (L5 since 2026-10-10, L6 since 2026-10-11,
# L7 since 2026-10-24, L8 and its Foxglove reading since 2026-10-28), L9
# since 2026-11-14, L10 since 2026-11-12 and L11 since 2026-12-04.
#
# L12 and L13 are hidden completely: they do not match the syllabus yet and
# open one at a time as their decks are finished. To reopen lecture N:
#   1. remove N from HIDDEN_LECTURES below,
#   2. restore its line in the toctree of lectures/index.rst,
#   3. turn its plain-text tags ("L7") back into links,
#      :doc:`L7 </lectures/lecture7/l7_index>`, in the glossary and on the
#      pages that mention it.
# The source files stay on disk.
# ---------------------------------------------------------------------------
HIDDEN_LECTURES = [12, 13]

exclude_patterns = [f"lectures/lecture{n}/**" for n in HIDDEN_LECTURES]

# Group projects are held back until they are posted: add one here
# ("assignments/gpN.rst", and drop its toctree line in assignments/index.rst)
# to hide it. GP2 was posted 2026-10-11, GP3 2026-11-01, GP4 2026-11-19.

# ---------------------------------------------------------------------------
# PyData Sphinx Theme
# ---------------------------------------------------------------------------
html_theme = "pydata_sphinx_theme"

html_theme_options = {
    # Logo (place files in _static/images/)
    "logo": {
        # No text: the logo already says ENPM818Z, and both linked to the home page.
        "alt_text": "ENPM818Z Fall 2026, home",
        "image_light": "_static/images/enpm818z_logo_light.svg",
        "image_dark": "_static/images/enpm818z_logo_dark.svg",
    },
    # Header / navbar icon links
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/zeidk/enpm818z-fall-2026-docs",
            "icon": "fa-brands fa-github",
            "type": "fontawesome",
        },
    ],
    "back_to_top_button": True,
    # Light/dark mode toggle
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    # Navigation
    "header_links_before_dropdown": 7,
    "navigation_depth": 3,
    "show_nav_level": 1,
    "show_toc_level": 1,
    "show_prev_next": True,
    # Footer
    "footer_start": ["copyright"],
    "footer_end": ["theme-version"],
    # Syntax highlighting for light and dark modes
    "pygments_light_style": "igor",
    "pygments_dark_style": "nord",
}

# Edit on GitHub button
html_context = {
    "github_user": "zeidk",
    "github_repo": "enpm818z-fall-2026-docs",
    "github_version": "main",
    "doc_path": "docs/source",
    "default_mode": "dark",
}

numfig = True
numfig_format = {
    "pseudocode": "Algorithm %s",
}

html_static_path = ["_static"]
# Files served as they are, next to the pages: the L10 interactive slides
# (_extra/lectures/lecture10/interactive/, copied by tools/sync_l10_interactive.sh).
html_extra_path = ["_extra"]
exclude_patterns.append("_extra/**")
master_doc = "index"

# MathJax with TeX input only: the site's math is all TeX, and the default bundle's MathML input also
# typeset the hidden MathML copies KaTeX puts in each L10 Try it panel (363 of them, work for nothing).
mathjax_path = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"

html_css_files = [
    "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css", "my.css",
    # The card a citation opens on hover (see ref-cards.js).
    "ref-cards.css",
]

# sidebar-persist.js loads without `defer` so the stored sidebar state is
# applied before the first paint (same as ENPM702).
html_js_files = [
    ("sidebar-persist.js", {"defer": None}),
    # Shape of the Read the Docs version menu; see the file's header.
    ("flyout-style.js", {"defer": "defer"}),
    # Opens the "More detail" box a deck link points at (l10_lecture.html#l10-more-...).
    ("open-target-dropdown.js", {"defer": "defer"}),
    # Swaps a themed figure to its _dark version in the dark theme (see the file's header).
    ("themed-figs.js", {"defer": "defer"}),
    # References on hover: each lecture's sources (generated), then the card (see ref-cards.js's header).
    ("l10w/l10-refs.js", {"defer": "defer"}),
    ("ref-cards.js", {"defer": "defer"}),
]