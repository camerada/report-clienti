#!/bin/sh
# Crea il PDF di un report CAME da un file HTML scritto col modello (resoconto/modello.html).
# Uso:  sh ~/github/report-clienti/resoconto/crea-pdf.sh report.html "Report.pdf"
# L'HTML puo' stare in qualsiasi repo: deve solo collegare "came.css" e "logo-came.png" per nome.
# Lo script lo copia in una cartella temporanea insieme a stile, logo e font, poi lo stampa con Chrome
# (senza intestazioni del browser, senza scaricare niente da internet).
set -eu
[ $# -eq 2 ] || { echo "Uso: sh crea-pdf.sh report.html uscita.pdf" >&2; exit 1; }
QUI=$(cd "$(dirname "$0")" && pwd)
HTML=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
case "$2" in /*) PDF=$2 ;; *) PDF=$(pwd)/$2 ;; esac
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
[ -x "$CHROME" ] || { echo "Manca Google Chrome in /Applications" >&2; exit 1; }

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/risorse"
cp "$QUI/came.css" "$QUI/logo-came.png" "$TMP/"
cp "$QUI"/../risorse/*.ttf "$TMP/risorse/"
# immagini accanto all'HTML (grafici, schermate) restano raggiungibili
for f in "$(dirname "$HTML")"/*.png "$(dirname "$HTML")"/*.jpg "$(dirname "$HTML")"/*.svg "$(dirname "$HTML")"/*.webp; do
  [ -f "$f" ] && [ "$(basename "$f")" != logo-came.png ] && cp "$f" "$TMP/"
done
cp "$HTML" "$TMP/report.html"

"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
  --virtual-time-budget=5000 --print-to-pdf="$PDF" "file://$TMP/report.html" 2>/dev/null
[ -s "$PDF" ] || { echo "PDF non creato" >&2; exit 1; }
echo "$PDF"
