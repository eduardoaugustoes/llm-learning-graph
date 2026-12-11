#!/bin/sh
# Rebuild everything from the source: book/src + kit/build.py -> index.html (screen) and next-word-machine.pdf (paper).
set -e
cd "$(dirname "$0")"
python3 build.py
python3 claims.py >/dev/null
LINT=~/.claude/skills/progressive-course/quiz_lint.py  # the progressive-course skill; skipped when absent
[ -f "$LINT" ] && python3 "$LINT" book.blocks.html >/dev/null
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TMP=.build; mkdir -p "$TMP"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=20000 --print-to-pdf="$TMP/text.pdf" "file://$PWD/print.html" 2>/dev/null
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=20000 --print-to-pdf="$TMP/sheets.pdf" "file://$PWD/../kit/sheets.html" 2>/dev/null
python3 -c "
import sys; from pypdf import PdfWriter, PdfReader
w = PdfWriter()
for f in sys.argv[1:3]: w.append(PdfReader(f))
w.write(sys.argv[3]); print(len(w.pages), 'pages ->', sys.argv[3])" "$TMP/text.pdf" "$TMP/sheets.pdf" "$PWD/next-word-machine.pdf"
