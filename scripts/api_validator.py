"""API validator — fetch users from a REST API and check every record.

Checks each user has: an integer id, a non-empty name, an email that
looks like an email, and an address with a city. Any record that fails
a check is reported, with the exact problem.

Usage:
    python scripts/api_validator.py
    python scripts/api_validator.py https://jsonplaceholder.typicode.com/users

The default API is JSONPlaceholder, a free demo API with synthetic data
(not real users). The `get` parameter exists so tests can pass a fake
fetcher and run without network.
"""
import re
import sys

import requests

DEFAULT_URL = "https://jsonplaceholder.typicode.com/users"
EMAIL_RE = re.compile(r".+@.+\..+")


def validate_user(user):
    """Check one user record. Returns a list of problems (empty = valid)."""
    problems = []
    if not isinstance(user.get("id"), int):
        problems.append("id is missing or not an integer")
    name = user.get("name")
    if not isinstance(name, str) or not name.strip():
        problems.append("name is missing or empty")
    email = user.get("email")
    if not isinstance(email, str) or not EMAIL_RE.match(email):
        problems.append("email is missing or not an email")
    address = user.get("address")
    if not isinstance(address, dict) or not address.get("city"):
        problems.append("address.city is missing or empty")
    company = user.get("company")
    if not isinstance(company, dict) or not company.get("name"):
        problems.append("company.name is missing or empty")
    return problems


def validate_users(users):
    """Validate a list of users. Returns a summary dict."""
    invalid = []
    for index, user in enumerate(users):
        problems = validate_user(user)
        if problems:
            invalid.append({"index": index, "id": user.get("id"), "problems": problems})
    return {
        "total": len(users),
        "valid": len(users) - len(invalid),
        "invalid": len(invalid),
        "invalid_users": invalid,
    }


def fetch_users(url=DEFAULT_URL, get=requests.get):
    """Fetch the users list from the API. Returns the parsed JSON."""
    response = get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    url = argv[0] if argv else DEFAULT_URL
    users = fetch_users(url)
    summary = validate_users(users)
    print(f"Total users: {summary['total']}")
    print(f"Valid: {summary['valid']}")
    print(f"Invalid: {summary['invalid']}")
    for bad in summary["invalid_users"]:
        print(f"  user id={bad['id']}: {', '.join(bad['problems'])}")
    return 0 if summary["invalid"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
