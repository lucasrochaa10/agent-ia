from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)  # Habilitar CORS para que el frontend pueda hacer fetch

DB_FILE = "posts.db"


def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            summary TEXT,
            url TEXT,
            date TEXT,
            image TEXT
        )
    """)
    conn.commit()
    conn.close()


@app.route("/api/posts", methods=["GET"])
def get_posts():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT title, summary, url, date, image FROM posts ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()

    posts = []
    for row in rows:
        posts.append({
            "title": row[0],
            "summary": row[1],
            "url": row[2],
            "date": row[3],
            "image": row[4]
        })

    return jsonify(posts)


@app.route("/api/posts", methods=["POST"])
def add_post():
    post = request.get_json()
    print("📩 Post recibido en backend:", post)  # <-- Aquí verás lo que llega del agente

    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO posts (title, summary, url, date, image) VALUES (?, ?, ?, ?, ?)",
              (post["title"], post["summary"], post["url"], post["date"], post["image"]))
    conn.commit()
    conn.close()

    return jsonify({"status": "ok", "message": "Post guardado"}), 201


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
