import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from scripts.api_validator import fetch_users, validate_user, validate_users

GOOD_USER = {
    "id": 1,
    "name": "Leanne Graham",
    "username": "Bret",
    "email": "Sincere@april.biz",
    "address": {"city": "Gwenborough"},
    "company": {"name": "Romaguera-Crona"},
}


def test_good_user_has_no_problems():
    assert validate_user(GOOD_USER) == []


def test_user_missing_email():
    user = dict(GOOD_USER, email="not-an-email")
    assert "email is missing or not an email" in validate_user(user)


def test_user_id_must_be_integer():
    user = dict(GOOD_USER, id="1")
    assert "id is missing or not an integer" in validate_user(user)


def test_user_missing_city_and_company():
    user = dict(GOOD_USER, address={}, company={})
    problems = validate_user(user)
    assert "address.city is missing or empty" in problems
    assert "company.name is missing or empty" in problems


def test_user_with_many_problems_reports_all():
    problems = validate_user({"id": "x", "name": "", "email": None})
    assert len(problems) == 5  # id, name, email, city, company


def test_validate_users_counts_valid_and_invalid():
    users = [GOOD_USER, dict(GOOD_USER, id=2, email="bad"), GOOD_USER]
    summary = validate_users(users)
    assert summary["total"] == 3
    assert summary["valid"] == 2
    assert summary["invalid"] == 1
    assert summary["invalid_users"][0]["id"] == 2


def test_validate_users_empty_list():
    assert validate_users([]) == {
        "total": 0,
        "valid": 0,
        "invalid": 0,
        "invalid_users": [],
    }


class FakeResponse:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


def test_fetch_users_uses_the_fetcher_and_returns_json():
    def fake_get(url, timeout):
        assert url == "https://example.com/users"
        assert timeout == 10
        return FakeResponse([GOOD_USER])

    users = fetch_users("https://example.com/users", get=fake_get)
    assert users == [GOOD_USER]
    assert validate_users(users)["valid"] == 1
