#!/bin/sh
# Use the project environment and include the repository scripts in PYTHONPATH.
set -eu
dest="${1:-.}"
mkdir -p "$dest"
for job in baseline plants phase sensitivity reselect entry priority conflict phase_zero; do
    python3 "$job.py" --out "$dest" > "$dest/$job.txt"
done
