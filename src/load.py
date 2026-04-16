import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def load_data(df):
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        auth_plugin='mysql_native_password'
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            user_id INT,
            post_id INT PRIMARY KEY,
            title TEXT
        )
    """)

    for _, row in df.iterrows():
        try:
            cursor.execute(
                "INSERT INTO posts (user_id, post_id, title) VALUES (%s, %s, %s)",
                (row['user_id'], row['post_id'], row['title'])
            )
        except:
            pass

    conn.commit()
    conn.close()