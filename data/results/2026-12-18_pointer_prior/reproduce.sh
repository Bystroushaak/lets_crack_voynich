#!/bin/sh
set -eu
dest="${1:-.}"
mkdir -p "$dest"
python3 prior.py --out "$dest"
python3 endings.py --out "$dest"
python3 converse.py --out "$dest"
python3 verify_prior.py --out "$dest"
python3 other_words.py --out "$dest"
python3 contacts.py --out "$dest"
