#!/bin/sh
set -eu
dest="${1:-.}"
mkdir -p "$dest"
python3 constraints.py --out "$dest"
python3 verify_contacts.py --out "$dest"
python3 contact_gaps.py --out "$dest"
python3 families.py --out "$dest"
