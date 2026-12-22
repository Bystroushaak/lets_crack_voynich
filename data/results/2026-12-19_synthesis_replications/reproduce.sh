#!/bin/sh
set -eu
dest="${1:-.}"
mkdir -p "$dest"
python3 synthesis_replications.py --data-dir ../.. --out "$dest/results.json"
python3 lag_separation_audit.py --data-dir ../.. --out "$dest/lag_separation_results.json"
