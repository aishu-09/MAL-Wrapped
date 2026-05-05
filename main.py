from api import fetch_all_anime, transform_anime_data
from db import upsert_anime_data


def main():
    raw_data = fetch_all_anime()
    print(f"Fetched {len(raw_data)} raw records")

    rows = transform_anime_data(raw_data)
    print(f"Transformed into {len(rows)} rows")

    try:
        upsert_anime_data(rows)
        print("Pipeline completed successfully!")
    except Exception as e:
        print(f"[ERROR] Pipeline failed: {e}")


if __name__ == "__main__":
    main()