from services import normalize_users, filter_users

SAMPLE_USERS = [
    {"id": 1, "name": "Example Student", "email": "sample@example.com",
     "city": "Sample City", "company": "Example Organization"},
    {"id": 2, "name": "Second Student", "email": "second@example.com",
     "city": "Unknown", "company": "Unknown"},
]


def test_search_ignores_case():
    result = filter_users(SAMPLE_USERS, "EXAMPLE", "")

    assert len(result) == 1
    assert result[0]["name"] == "Example Student"


def test_unknown_city_returns_no_users():
    result = filter_users(SAMPLE_USERS, "", "Atlantis")

    assert result == []


def test_missing_address_is_handled():
    raw = [{"id": 3, "name": "No Address", "email": "none@example.com"}]

    result = normalize_users(raw)

    assert result[0]["city"] == "Unknown"
    assert result[0]["company"] == "Unknown"