#!/bin/sh
set -eu
dest="${1:-.}"
mkdir -p "$dest"
python3 slots.py --out "$dest"
python3 collisions.py --out "$dest"
python3 check_slots.py --out "$dest"
