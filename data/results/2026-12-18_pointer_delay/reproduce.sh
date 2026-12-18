#!/bin/sh
# Run from this directory in the project environment. Optionally supply an output directory.
set -eu
dest="${1:-.}"
mkdir -p "$dest"
for job in delay checks natural matched marks transfer brute placements stress preceding last; do
    python3 "$job.py" --out "$dest" > "$dest/$job.txt"
done
python3 -I -S three_marks.py > "$dest/three_marks.txt"
python3 -I -S seam.py > "$dest/seam.txt"
