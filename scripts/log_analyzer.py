"""Log analyzer — read a log file and count what happened.

Expected line format (one event per line):
    2026-11-25 10:00:01 INFO User logged in
    2026-11-25 10:00:02 ERROR Database connection failed

Usage:
    python scripts/log_analyzer.py data/sample.log
"""
import re
import sys
from collections import Counter

LINE_RE = re.compile(
    r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (INFO|WARNING|ERROR|DEBUG) (.*)$"
)


def parse_line(line):
    """Parse one log line. Returns {'time', 'level', 'message'} or None."""
    match = LINE_RE.match(line.strip())
    if not match:
        return None
    return {"time": match.group(1), "level": match.group(2), "message": match.group(3)}


def analyze_log(path):
    """Analyze a log file. Returns a summary dict.

    {
        'total': lines read,
        'by_level': {'INFO': n, 'WARNING': n, 'ERROR': n, ...},
        'errors': [{'message': str, 'count': n}, ...] sorted by count,
        'unknown_lines': lines that did not match the format,
    }
    """
    by_level = Counter()
    error_messages = Counter()
    total = 0
    unknown = 0
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            total += 1
            parsed = parse_line(line)
            if parsed is None:
                unknown += 1
                continue
            by_level[parsed["level"]] += 1
            if parsed["level"] == "ERROR":
                error_messages[parsed["message"]] += 1
    errors = [
        {"message": message, "count": count}
        for message, count in error_messages.most_common()
    ]
    return {
        "total": total,
        "by_level": dict(by_level),
        "errors": errors,
        "unknown_lines": unknown,
    }


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) != 1:
        print("Usage: python scripts/log_analyzer.py <log-file>")
        return 2
    summary = analyze_log(argv[0])
    print(f"Total lines: {summary['total']}")
    for level, count in sorted(summary["by_level"].items()):
        print(f"  {level}: {count}")
    print(f"Unknown lines: {summary['unknown_lines']}")
    print("Top errors:")
    for error in summary["errors"][:5]:
        print(f"  {error['count']}x {error['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
