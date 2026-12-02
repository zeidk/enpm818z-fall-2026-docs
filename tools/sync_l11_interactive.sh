#!/usr/bin/env bash
# Copy the L11 interactive slides (built by make_interactive.py in the slides repo)
# into docs/source/_extra/lectures/lecture11/interactive/, which Sphinx serves as is.
# The slides folder holds two pages since 2026-12-02: L11_interactive.html, the shorter
# deck taught in class, and L11_full.html, every slide. The docs serve the full one,
# under the web name L11_interactive.html that the docs pages link.
# Replaces only that folder. Run from the docs repo root.
set -euo pipefail
SRC="${1:-../../latex/enpm818z-fall-2026-latex/slides/lectures/lecture11/interactive}"
DST="docs/source/_extra/lectures/lecture11/interactive"
for p in L11_full.html L11_interactive_assets katex; do
  [ -e "$SRC/$p" ] || { echo "missing: $SRC/$p" >&2; exit 1; }
done
rm -rf "$DST"
mkdir -p "$DST"
cp -r "$SRC/L11_interactive_assets" "$SRC/katex" "$DST/"
cp "$SRC/L11_full.html" "$DST/L11_interactive.html"
if grep -q -e 'ENPMnote' -e 'presenter' "$DST/L11_interactive.html"; then echo "warning: the page still mentions notes or the presenter" >&2; fi
du -sh "$DST"
