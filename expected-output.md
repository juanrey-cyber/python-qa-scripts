# Expected output — Python QA Scripts

**Verified 26-nov-2026: 18 tests passed, 0 failed (pytest 9.2.0, Python 3.12.3). Both CLIs also verified end to end.**

## pytest run

Command: `pytest -v`

```
tests/test_api_validator.py::test_good_user_has_no_problems PASSED
tests/test_api_validator.py::test_user_missing_email PASSED
tests/test_api_validator.py::test_user_id_must_be_integer PASSED
tests/test_api_validator.py::test_user_missing_city_and_company PASSED
tests/test_api_validator.py::test_user_with_many_problems_reports_all PASSED
tests/test_api_validator.py::test_validate_users_counts_valid_and_invalid PASSED
tests/test_api_validator.py::test_validate_users_empty_list PASSED
tests/test_api_validator.py::test_fetch_users_uses_the_fetcher_and_returns_json PASSED
tests/test_log_analyzer.py::test_parse_line_valid PASSED
tests/test_log_analyzer.py::test_parse_line_error_level PASSED
tests/test_log_analyzer.py::test_parse_line_garbage_returns_none PASSED
tests/test_log_analyzer.py::test_analyze_sample_log_counts PASSED
tests/test_log_analyzer.py::test_analyze_real_sample_log PASSED
tests/test_log_analyzer.py::test_analyze_empty_log PASSED
tests/test_log_analyzer.py::test_analyze_missing_file_raises PASSED
tests/test_report_generator.py::test_report_is_created_with_log_section PASSED
tests/test_report_generator.py::test_report_lists_invalid_users PASSED
tests/test_report_generator.py::test_report_with_no_errors PASSED

============================== 18 passed in 0.17s ==============================
```

## Log analyzer CLI

Command: `python scripts/log_analyzer.py data/sample.log`

```
Total lines: 20
  DEBUG: 1
  ERROR: 4
  INFO: 11
  WARNING: 3
Unknown lines: 1
Top errors:
  3x Database connection failed
  1x Payment gateway timeout
```

## API validator CLI (live demo API)

Command: `python scripts/api_validator.py`

```
Total users: 10
Valid: 10
Invalid: 0
```

**Totals: 3 scripts · 18 tests · 18 passed · 0 failed.**
