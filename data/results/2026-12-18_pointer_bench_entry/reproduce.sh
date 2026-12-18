#!/bin/sh
# From this directory use the project environment and put scripts on PYTHONPATH.
set -eu
dest="${1:-.}"
mkdir -p "$dest"
run_experiment(){
    python3 "$1.py" --out "$dest" > "$dest/$2.txt"
}
run_experiment bench_search search
run_experiment bench_replay replay
run_experiment evaluate evaluate
run_experiment trade trade
run_experiment guarded guarded
run_experiment all_spans spans
run_experiment order order
run_experiment whole whole
run_experiment narrow narrow
run_experiment verify_entry verification
python3 -I -S opposite.py --narrow --phase 16 'cholal dy cheeody okeeey cheodaiin aldy' > "$dest/trace.txt"
python3 -I -S opposite.py --narrow > "$dest/f54v.txt"
python3 -I -S opposite.py --narrow 'qokcho daiin cheeodam' > "$dest/f57r.txt"
