"""Report generator — turn analysis results into a Markdown report.

Takes the summary dicts from log_analyzer and api_validator and writes
a short human-readable report. Used by QA to share results with the team.

Usage (from Python):
    from scripts.log_analyzer import analyze_log
    from scripts.api_validator import validate_users
    from scripts.report_generator import generate_report
    generate_report(analyze_log('data/sample.log'), validate_users(users), 'report.md')
"""
from datetime import date


def generate_report(log_summary, validation_summary, output_path):
    """Write a Markdown report. Returns the output path."""
    lines = []
    lines.append("# QA Report")
    lines.append("")
    lines.append(f"Date: {date.today().isoformat()}")
    lines.append("")
    lines.append("## Log analysis")
    lines.append("")
    lines.append(f"Total lines: {log_summary['total']}")
    lines.append(f"Unknown lines: {log_summary['unknown_lines']}")
    lines.append("")
    lines.append("| Level | Count |")
    lines.append("|-------|-------|")
    for level, count in sorted(log_summary["by_level"].items()):
        lines.append(f"| {level} | {count} |")
    lines.append("")
    lines.append("### Top errors")
    lines.append("")
    if log_summary["errors"]:
        for error in log_summary["errors"][:5]:
            lines.append(f"- {error['count']}x {error['message']}")
    else:
        lines.append("No errors found.")
    lines.append("")
    lines.append("## API validation")
    lines.append("")
    lines.append(f"Total users: {validation_summary['total']}")
    lines.append(f"Valid: {validation_summary['valid']}")
    lines.append(f"Invalid: {validation_summary['invalid']}")
    lines.append("")
    if validation_summary["invalid_users"]:
        for bad in validation_summary["invalid_users"]:
            lines.append(f"- user id={bad['id']}: {', '.join(bad['problems'])}")
    else:
        lines.append("All users valid.")
    lines.append("")
    text = "\n".join(lines)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return output_path
