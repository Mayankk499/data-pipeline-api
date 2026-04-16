from flask import Flask, jsonify, request
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        auth_plugin='mysql_native_password'
    )

@app.route("/posts", methods=["GET"])
def get_posts():
    user_id = request.args.get("user_id")

    conn = get_db_connection()
    cursor = conn.cursor()

    if user_id:
        cursor.execute("SELECT * FROM posts WHERE user_id=%s", (user_id,))
    else:
        cursor.execute("SELECT * FROM posts")

    rows = cursor.fetchall()
    conn.close()

    data = [
        {"user_id": r[0], "post_id": r[1], "title": r[2]}
        for r in rows
    ]

    return jsonify(data)


@app.route("/posts/<int:user_id>", methods=["GET"])
def get_user_posts(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM posts WHERE user_id=%s", (user_id,))
    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {"user_id": r[0], "post_id": r[1], "title": r[2]}
        for r in rows
    ])


if __name__ == "__main__":
    app.run(debug=True)
    