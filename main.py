from api import fetch_all_anime, transform_anime_data
from db import upsert_anime_data


def main():
    raw_data = fetch_all_anime()
    print(f"Fetched {len(raw_data)} raw records")


if __name__ == "__main__":
    main()