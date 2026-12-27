#!/bin/bash
# Make a poster of the card front, ready to upload to FedEx Office or Staples.
#
#   ./make_poster.sh                                  # 36x48, dark, the default title
#   ./make_poster.sh "2028 Boston Haydn Marathon"     # a different title
#   ./make_poster.sh "2028 Boston Haydn Marathon" 24x36
#
# Optional environment variables:
#   THEME=light    white background instead of dark
#   MARGIN=1       inches kept clear of content on each side (the background still
#                  runs to the edge, so a slightly off trim never shows white)
#   BLEED=0.125    add bleed on each side, only if the shop asks for it; the
#                  default is a PDF at exactly the poster's size, which is what
#                  the FedEx and Staples upload pages expect.
#
# Writes "output/<title> - <size>.pdf" plus a small .png preview beside it.
set -euo pipefail

TITLE="${1:-2027 Philadelphia Haydn Marathon}"
SIZE="${2:-36x48}"
THEME="${THEME:-dark}"
MARGIN="${MARGIN:-1}"
BLEED="${BLEED:-0}"

OUTDIR="./output"
OUT="${OUTDIR}/${TITLE} - ${SIZE}.pdf"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/haydn-poster.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT

uv run src/annotation.py -t "$THEME" -o "$TMP/annotation.pdf"
uv run src/quartet-info-table.py -t "$THEME" -s "$SIZE" --title "$TITLE" \
    --margin "$MARGIN" --bleed "$BLEED" \
    -a "$TMP/annotation.pdf" -c ./colors/sashamaps.json -d ./data -o "$OUT"

# A preview to eyeball before uploading (needs poppler: brew install poppler).
if command -v pdftoppm >/dev/null; then
    pdftoppm -png -singlefile -scale-to 1600 "$OUT" "${OUT%.pdf}"
fi
echo "Wrote $OUT"
