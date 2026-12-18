#!/bin/sh
set -eu
dest="${1:-.}"
mkdir -p "$dest"
python3 distance.py --out "$dest"
python3 neighbours.py --out "$dest"
python3 passage.py --out "$dest"
python3 suffix.py --out "$dest"
python3 arrangements.py --out "$dest"
python3 -I -S walk.py > "$dest/f107r.txt"
