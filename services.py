def _text_or_unknown(value):
    if isinstance(value, str) and value.strip():
        return value.strip()
    return "Unknown"


def normalize_users(raw_records):
    users = []
    for record in raw_records:
        if not isinstance(record, dict):
            continue  # skip anything that isn't a user object

        address = record.get("address")
        if not isinstance(address, dict):
            address = {}

        company = record.get("company")
        if not isinstance(company, dict):
            company = {}

        users.append({
            "id": record.get("id"),
            "name": _text_or_unknown(record.get("name")),
            "email": _text_or_unknown(record.get("email")),
            "city": _text_or_unknown(address.get("city")),
            "company": _text_or_unknown(company.get("name")),
        })
    return users


def filter_users(users, search_text="", city=""):
    search = search_text.strip().casefold()
    wanted_city = city.strip().casefold()
    matches = []

    for user in users:
        name = user["name"].casefold()
        user_city = user["city"].casefold()

        text_ok = search in name or search in user_city
        city_ok = wanted_city in user_city

        if text_ok and city_ok:
            matches.append(user)
    return matches