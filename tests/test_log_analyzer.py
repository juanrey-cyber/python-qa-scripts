import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from scripts.log_analyzer import analyze_log, parse_line


def test_parse_line_valid():
    parsed = parse_line("2026-11-25 08:00:01 INFO Server started")
    assert parsed == {
        "time": "2026-11-25 08:00:01",
        "level": "INFO",
        "message": "Server started",
    }


def test_parse_line_error_level():
    parsed = parse_line("2026-11-25 08:00:06 ERROR Database connection failed")
    assert parsed["level"] == "ERROR"
    assert parsed["message"] == "Database connection failed"


def test_parse_line_garbage_returns_none():
    assert parse_line("this line does not follow the format") is None
    assert parse_line("") is None
    assert parse_line("2026-11-25 08:00:01 SOMETHING else") is None


def test_analyze_sample_log_counts(tmp_path):
    log = tmp_path / "test.log"
    log.write_text(
        "2026-11-25 08:00:01 INFO A\n"
        "2026-11-25 08:00:02 WARNING B\n"
        "2026-11-25 08:00:03 ERROR C\n"
        "2026-11-25 08:00:04 ERROR C\n"
        "2026-11-25 08:00:05 INFO D\n"
        "garbage line\n",
        encoding="utf-8",
    )
    summary = analyze_log(str(log))
    assert summary["total"] == 6
    assert summary["by_level"] == {"INFO": 2, "WARNING": 1, "ERROR": 2}
    assert summary["unknown_lines"] == 1
    assert summary["errors"] == [{"message": "C", "count": 2}]


def test_analyze_real_sample_log():
    here = os.path.dirname(__file__)
    summary = analyze_log(os.path.join(here, "..", "data", "sample.log"))
    assert summary["total"] == 20
    assert summary["by_level"] == {"INFO": 11, "WARNING": 3, "ERROR": 4, "DEBUG": 1}
    assert summary["unknown_lines"] == 1
    assert summary["errors"][0] == {"message": "Database connection failed", "count": 3}


def test_analyze_empty_log(tmp_path):
    log = tmp_path / "empty.log"
    log.write_text("", encoding="utf-8")
    summary = analyze_log(str(log))
    assert summary == {"total": 0, "by_level": {}, "errors": [], "unknown_lines": 0}


def test_analyze_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        analyze_log("does-not-exist.log")
