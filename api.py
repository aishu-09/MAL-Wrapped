import os
import requests
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
BASE_URL = "https://api.myanimelist.net/v2"

def get_headers():
    return {
        "Authorization": f"Bearer {ACCESS_TOKEN}"
    }


def fetch_anime_page(url, params=None):
    response = requests.get(url, headers=get_headers(), params=params)

    if response.status_code != 200:
        raise Exception(f"API request failed: {response.status_code}, {response.text}")

    return response.json()


def fetch_all_anime():
    url = f"{BASE_URL}/users/@me/animelist"
    params = {
        "fields": "list_status",
        "limit": 100
    }

    all_data = []

    while url:
        data = fetch_anime_page(url, params)

        all_data.extend(data["data"])

        url = data.get("paging", {}).get("next")
        params = None

    return all_data


def transform_anime_data(raw_data):
    rows = []

    for item in raw_data:
        node = item["node"]
        ls = item["list_status"]

        rows.append((
            node["id"],
            node["title"],
            ls["status"],
            ls["score"],
            ls["num_episodes_watched"],
            ls["is_rewatching"]
        ))

    return rows