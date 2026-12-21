import requests

USERS_URL = "https://jsonplaceholder.typicode.com/users"


class ApiError(Exception):
    """Raised when user data cannot be retrieved."""


def fetch_users():
    try:
        response = requests.get(USERS_URL, timeout=10)
        response.raise_for_status()
        records = response.json()
    except ValueError as error:
        raise ApiError("The service sent data that is not valid JSON.") from error
    except requests.RequestException as error:
        raise ApiError("The service is unavailable. Please try again later.") from error

    if not isinstance(records, list):
        raise ApiError("The service sent data in an unexpected format.")

    return records