#!/bin/sh
set -eu
dest="${1:-.}"
mkdir -p "$dest"
python3 survival.py --out "$dest"
python3 check_runs.py --out "$dest"
python3 distribution.py --out "$dest"
python3 initial.py --out "$dest"
python3 repeats.py --out "$dest"
