import os
from dotenv import load_dotenv
from mysql import connector

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_PORT = os.getenv("MYSQL_PORT")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")

def get_connection():
    return connector.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE
    )

def upsert_anime_data(rows):
    connection = get_connection()
    cursor = connection.cursor()

    UPSERT_SQL = """
    INSERT INTO user_list
    (anime_id, title, status, score, num_episodes_watched, is_rewatching)
    VALUES (%s, %s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
        title = VALUES(title),
        status = VALUES(status),
        score = VALUES(score),
        num_episodes_watched = VALUES(num_episodes_watched),
        is_rewatching = VALUES(is_rewatching)
    """

    try:
        cursor.executemany(UPSERT_SQL, rows)
        connection.commit()
        print(f"[SUCCESS] Inserted/updated {len(rows)} rows")

    except Exception as e:
        connection.rollback()
        print(f"[ERROR] {e}")

    finally:
        cursor.close()
        connection.close()