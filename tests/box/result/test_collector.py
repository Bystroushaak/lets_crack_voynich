import datetime
import dataclasses
import tomllib

from box import result
from box.result import collector

RUN = {
    "date": datetime.date(2026, 10, 30),
    "started": "2026-10-30 18:00 UTC",
    "transcription": "remotefox",
    "alphabet": "canon",
    "alphabet_sha": "61acb5910ca0" * 4,
    "commit": "8d22f6f4",
    "fast": False,
    "only": "",
    "seconds": 3.0,
}


def a_result(name: str, value: float, passed: bool | None = None, verdict: str = "description") -> result.Result:
    return result.Result(
        name,
        name.replace("_", " "),
        "?",
        f"{name} říká {value}.",
        (result.Number("bits", value, "bitu", "nad nulou"),),
        "nula",
        result.Check(passed, "kontrola"),
        verdict,
        ("I145",),
        log=f"{name}_run.txt",
        seconds=1.5,
    )


def test_folder_name_makes_the_profile_safe_for_a_path():
    assert (
        collector.folder_name(datetime.date(2026, 10, 30), "zl", "rs_hook+bench=mark")
        == "2026-10-30_analysis_zl_rs_hook-bench-mark"
    )


def test_write_reads_back_and_the_catalog_header_parses(tmp_path):
    folder = tmp_path / "2026-10-30_analysis_remotefox_canon"
    results = [
        a_result("seam_table_canon", 0.19),
        a_result("qo_after_y_pages", 1.2, passed=False, verdict="check failed"),
    ]
    collector.write(folder, RUN, results, None)
    run, back = result.load(folder / collector.TOML)
    assert back == results
    assert run["previous"] == ""
    readme = (folder / collector.README).read_text(encoding="utf-8")
    header = tomllib.loads(readme.split("```toml\n", 1)[1].split("```", 1)[0])
    assert header["facts"] == ["I145"] and header["date"] == datetime.date(2026, 10, 30)


def test_markdown_says_each_analysis_once_and_flags_a_failed_control(tmp_path):
    folder = tmp_path / "2026-10-30_analysis_remotefox_canon"
    collector.write(
        folder,
        RUN,
        [
            a_result("seam_table_canon", 0.19),
            a_result("qo_after_y_pages", 1.2, passed=False, verdict="check failed"),
        ],
        None,
    )
    text = (folder / collector.MARKDOWN).read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if line.startswith("- ")]
    assert len(lines) == 2
    assert lines[1].startswith("- ⚠ ") and "the numbers are not a fact" in lines[1]
    assert "The first run" in text


def test_markdown_puts_what_moved_on_top(tmp_path):
    first = tmp_path / "2026-10-29_analysis_zl_canon"
    collector.write(first, RUN, [a_result("seam_table_canon", 0.19), a_result("q_origin", 0.11)], None)
    second = tmp_path / "2026-10-30_analysis_remotefox_canon"
    previous = collector.previous_run(tmp_path, second)
    assert previous == first / collector.TOML
    collector.write(
        second,
        RUN,
        [a_result("seam_table_canon", 0.2), a_result("q_origin", 0.11), a_result("bench_neighbours", 0.3)],
        previous,
    )
    text = (second / collector.MARKDOWN).read_text(encoding="utf-8")
    moved = text.split("## What changed against the run 2026-10-29_analysis_zl_canon", 1)[1].split("## Results", 1)[0]
    assert "nad nulou 0,190 → 0,200 bitu" in moved
    assert "bench neighbours:** new in the battery" in moved
    assert "Unchanged (1): q origin" in moved


def test_previous_prefers_the_same_setting_then_any(tmp_path):
    for k, name in enumerate(("2026-10-28_analysis_remotefox_canon", "2026-10-29_analysis_zl_canon")):
        collector.write(tmp_path / name, dict(RUN, started=f"2026-10-2{8 + k} 18:00 UTC"), [a_result("q_origin", 0.1)], None)
    assert (
        collector.previous_run(tmp_path, tmp_path / "2026-10-30_analysis_remotefox_canon").parent.name
        == "2026-10-28_analysis_remotefox_canon"
    )
    assert (
        collector.previous_run(tmp_path, tmp_path / "2026-10-30_analysis_remotefox_rs_hook").parent.name
        == "2026-10-29_analysis_zl_canon"
    )
    assert (
        collector.previous_run(tmp_path, tmp_path / "2026-10-29_analysis_zl_canon").parent.name
        == "2026-10-29_analysis_zl_canon"
    )


def test_numpy_values_write_valid_toml(tmp_path):
    import numpy as np

    found = a_result("seam_table_canon", np.float64(0.19))
    collector.write(tmp_path / "2026-10-30_analysis_zl_canon", RUN, [found], None)
    assert result.load(tmp_path / "2026-10-30_analysis_zl_canon" / collector.TOML)[1][0].numbers[0].value == 0.19


def test_previous_goes_by_the_time_of_the_run_not_by_the_name(tmp_path):
    collector.write(tmp_path / "2026-10-30_analysis_zl_canon", dict(RUN, started="2026-10-30 18:00 UTC"), [a_result("q_origin", 0.1)], None)
    found = collector.previous_run(tmp_path, tmp_path / "2026-10-30_analysis_remotefox_canon")
    assert found.parent.name == "2026-10-30_analysis_zl_canon"


def test_a_long_list_of_moved_numbers_is_cut(tmp_path):
    many = lambda value: result.Result("q_origin", "q", "?", "", tuple(result.Number(f"n{k}", value) for k in range(7)), "", result.Check(None, ""), "description")  # noqa: E731
    lines = collector.changes([many(1.0)], [many(2.0)])
    assert lines[0].count("→") == collector.SHOWN_MOVES and "and 3 more numbers" in lines[0]


def test_differences_ignore_the_time_and_see_any_other_bit(tmp_path):
    collector.write(tmp_path / "2026-10-30_analysis_a", RUN, [a_result("seam_table_canon", 0.19)], None)
    later = dict(RUN, started="2026-10-30 19:00 UTC", seconds=9.0)
    collector.write(tmp_path / "2026-10-30_analysis_b", later, [dataclasses.replace(a_result("seam_table_canon", 0.19), seconds=7.0)], tmp_path / "2026-10-30_analysis_a" / collector.TOML)
    assert collector.differences(tmp_path / "2026-10-30_analysis_a" / collector.TOML, tmp_path / "2026-10-30_analysis_b" / collector.TOML) == []

    collector.write(tmp_path / "2026-10-30_analysis_c", RUN, [a_result("seam_table_canon", 0.19 + 1e-15)], None)
    moved = collector.differences(tmp_path / "2026-10-30_analysis_a" / collector.TOML, tmp_path / "2026-10-30_analysis_c" / collector.TOML)
    assert len(moved) == 2 and all(line.startswith("seam_table_canon.") for line in moved)


def borderline_result(repeats: list[float] | None, cost_light: bool = True) -> result.Result:
    def drawn(z: float) -> result.Result:
        bound = result.bound("K2 random", z, "< 2", label="nejhorší |z| náhodných lavic", z=True)
        return dataclasses.replace(a_result("bench_neighbours", 0.4, bound.holds(), "holds" if bound.holds() else "check failed"), check=result.Check(bound.holds(), "kontrola", bounds=(bound,)))

    return result.borderline(drawn(1.24), [drawn(z) for z in repeats] if repeats is not None else None)


def test_a_borderline_result_reads_as_not_a_fact_and_round_trips(tmp_path):
    folder = tmp_path / "2026-10-31_analysis_zl_canon"
    results = [borderline_result([0.3, 2.1, 1.0, 1.5, 2.4]), dataclasses.replace(borderline_result(None), name="bench_heavy")]
    collector.write(folder, RUN, results, None)
    run, back = result.load(folder / collector.TOML)
    assert back == results
    data = tomllib.loads((folder / collector.TOML).read_text(encoding="utf-8"))
    assert [r["check"]["standing"] for r in data["result"]] == ["borderline", "borderline (not repeated)"]
    assert data["result"][0]["check"]["margin"] == results[0].check.margin()
    text = (folder / collector.MARKDOWN).read_text(encoding="utf-8")
    assert "◐ **bench neighbours** (I145), borderline, not a fact:" in text
    assert "passed 3×: borderline, not a fact" in text and "the draws were not repeated: borderline, not a fact" in text
    assert "Borderline 2" in text
