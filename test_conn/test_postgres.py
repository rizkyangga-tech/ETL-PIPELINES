import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def test_connection():
    try:
        conn = psycopg2.connect(
            host=os.getenv("POSTGRES_HOST"),
            port=os.getenv("POSTGRES_PORT"),
            database=os.getenv("POSTGRES_DB"),
            user=os.getenv("POSTGRES_USER"),
            password=os.getenv("POSTGRES_PASSWORD")
        )

        cursor = conn.cursor()
        cursor.execute("SELECT version();")

        version = cursor.fetchone()
        print("Connected to PostgreSQL")
        print("Postgres version:", version[0])

        cursor.close()
        conn.close()

    except Exception as e:
        print("Connection failed")
        print("Error:", e)

if __name__ == "__main__":
    test_connection()
