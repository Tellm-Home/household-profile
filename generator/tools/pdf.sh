#!/bin/zsh
# A PDF with one page per stretch of the built household page, cut only between sections or cards.
# usage: generator/tools/pdf.sh <household.html> <out.pdf> <y0=0> <y1> ... <yN=page height>
T=$(mktemp -d)
C="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
HERE=$(cd "$(dirname "$0")" && pwd)
SRC="$1"; OUT="$2"; shift 2
BASE="file://$(cd "$(dirname "$SRC")" && pwd | sed 's/ /%20/g')/"
Y=("$@"); L=()
for (( i=1; i<${#Y[@]}; i++ )); do
  top=${Y[$i]}; bot=${Y[$((i+1))]}; h=$((bot-top))
  sed -e "s#<head>#<head><base href=\"$BASE\">#" -e "s#</style>#html,body{overflow:hidden}.page{width:390px;max-width:none;margin:-${top}px 0 0}</style>#" "$SRC" > $T/slice.html
  "$C" --headless=new --hide-scrollbars --force-device-scale-factor=2 --window-size=390,$h --virtual-time-budget=6000 --screenshot=$T/p$i.png "file://$T/slice.html#all" 2>/dev/null
  sips -s format jpeg -s formatOptions 90 $T/p$i.png --out $T/p$i.jpg >/dev/null; L+=($T/p$i.jpg)
done
swift "$HERE/img2pdf.swift" "$OUT" 390 $L
rm -rf $T
