# 2026-10-31 analysis_remotefox_canon

```toml
name = "analysis_remotefox_canon"
date = 2026-10-31
datum_zdroj = "battery run"
family = ""
what = "Battery of analyses (21), text remotefox, alphabet canon"
question = "Current view of the manuscript through the analyses: each analysis in one sentence with its check, changes against the previous run."
measure = "each analysis its own (analysis_results.toml)"
null = "each analysis its own"
control = "for each analysis separately; failed for 5 of 21, borderline for 7"
script = "scripts/analysis/run_all.py"
scripts = ["scripts/analysis/run_all.py", "scripts/analysis/kolo/beak_window_words.py", "scripts/analysis/kolo/f76r_ruler_line.py", "scripts/analysis/kolo/wheel_atlas.py", "scripts/analysis/kolo/wheel_atlas_page_turn.py", "scripts/analysis/kolo/wheel_atlas_rules.py", "scripts/analysis/kolo/wheel_coverage_bound.py", "scripts/analysis/kolo/word_start_ring.py", "scripts/analysis/lavice/bench_event.py", "scripts/analysis/lavice/bench_neighbours.py", "scripts/analysis/lavice/bench_shape_page.py", "scripts/analysis/popisky/rosette_roman_read.py", "scripts/analysis/q/q_origin.py", "scripts/analysis/q/q_quarter_sign.py", "scripts/analysis/q/qo_after_y_pages.py", "scripts/analysis/sev/seam_table_canon.py", "scripts/analysis/sev/seam_without_state.py", "scripts/analysis/slovo/abbreviation_law.py", "scripts/analysis/stranka/e_i_one_knob.py", "scripts/analysis/stranka/f66r_column_e.py", "scripts/analysis/stranka/i_state_mark.py", "scripts/analysis/stranka/minim_agreement.py"]
commit = "8d429d7f"
verdict = "description"
result = "21 analyses, overview in analysis.md"
zdroj_vysledku = "analysis.md"
facts = ["I231", "I198", "I197", "I188", "I217", "I215", "I216", "I160", "I232", "I234", "I145", "I90", "I214", "I207", "I222", "I220"]
files = ["analysis_results.toml", "analysis.md", "beak_window_words_run.txt", "f76r_ruler_line_run.txt", "wheel_atlas_run.txt", "wheel_atlas_page_turn_run.txt", "wheel_atlas_rules_run.txt", "wheel_coverage_bound_run.txt", "word_start_ring_run.txt", "bench_event_run.txt", "bench_neighbours_run.txt", "bench_shape_page_run.txt", "rosette_roman_read_run.txt", "q_origin_run.txt", "q_quarter_sign_run.txt", "qo_after_y_pages_run.txt", "seam_table_canon_run.txt", "seam_without_state_run.txt", "abbreviation_law_run.txt", "e_i_one_knob_run.txt", "f66r_column_e_run.txt", "i_state_mark_run.txt", "minim_agreement_run.txt"]
data_in_git = true
filled = "battery"
```

Overview for RemoteFox: [analysis.md](analysis.md). Numbers for agents: [analysis_results.toml](analysis_results.toml).
