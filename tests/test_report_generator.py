import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from scripts.report_generator import generate_report

LOG_SUMMARY = {
    "total": 20,
    "by_level": {"INFO": 11, "WARNING": 3, "ERROR": 4, "DEBUG": 1},
    "errors": [
        {"message": "Database connection failed", "count": 3},
        {"message": "Payment gateway timeout", "count": 1},
    ],
    "unknown_lines": 1,
}

VALIDATION_SUMMARY = {
    "total": 10,
    "valid": 10,
    "invalid": 0,
    "invalid_users": [],
}


def test_report_is_created_with_log_section(tmp_path):
    out = tmp_path / "report.md"
    result = generate_report(LOG_SUMMARY, VALIDATION_SUMMARY, str(out))
    assert result == str(out)
    text = out.read_text(encoding="utf-8")
    assert "# QA Report" in text
    assert "Total lines: 20" in text
    assert "| ERROR | 4 |" in text
    assert "3x Database connection failed" in text
    assert "All users valid." in text


def test_report_lists_invalid_users(tmp_path):
    validation = {
        "total": 2,
        "valid": 1,
        "invalid": 1,
        "invalid_users": [
            {"index": 1, "id": 2, "problems": ["email is missing or not an email"]}
        ],
    }
    out = tmp_path / "report.md"
    generate_report(LOG_SUMMARY, validation, str(out))
    text = out.read_text(encoding="utf-8")
    assert "Invalid: 1" in text
    assert "user id=2: email is missing or not an email" in text


def test_report_with_no_errors(tmp_path):
    log = dict(LOG_SUMMARY, errors=[], by_level={"INFO": 5}, total=5, unknown_lines=0)
    out = tmp_path / "report.md"
    generate_report(log, VALIDATION_SUMMARY, str(out))
    assert "No errors found." in out.read_text(encoding="utf-8")
