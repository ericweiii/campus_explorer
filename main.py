from api_client import ApiError, fetch_users
from services import normalize_users, filter_users
from storage import save_json

def main():
    print("Campus Information Explorer")

    try:
        records = fetch_users()
    except ApiError:
        print("Could not retrieve records. Check your connection and try again.")
        return

    users = normalize_users(records)

    search = input("Enter name to search (or leave blank): ")
    city = input("Enter city to search (or leave blank): ")
    matches = filter_users(users, search, city)

    label = "match" if len(matches) == 1 else "matches"
    print(f"{len(matches)} {label} found")

    if not matches:
        return

    for user in matches:
        print(f"{user['name']} | {user['city']}")

    answer = input("Save matches to JSON? (y/n): ").strip().casefold()
    if answer == "y":
        try:
            save_json(matches, "output/results.json")
            print("Saved to output/results.json")
        except OSError:
            print("Could not save the file. Check the folder permissions.")
    else:
        print("Results not saved.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")