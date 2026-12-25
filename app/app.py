import os
import time

import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)


def get_conn():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        dbname=os.environ.get("DB_NAME", "todos"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD", "postgres"),
    )


def init_db():
    # Thử kết nối tối đa 10 lần, vì database có thể khởi động chậm hơn app
    for _ in range(10):
        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute(
                "CREATE TABLE IF NOT EXISTS todos ("
                "id SERIAL PRIMARY KEY, "
                "title TEXT NOT NULL, "
                "done BOOLEAN DEFAULT FALSE)"
            )
            conn.commit()
            cur.close()
            conn.close()
            return
        except psycopg2.OperationalError:
            time.sleep(2)
    raise RuntimeError("Khong ket noi duoc database")


@app.route("/")
def home():
    return jsonify(message="Xin chao tu DevOps project!")


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/todos", methods=["GET"])
def list_todos():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, done FROM todos ORDER BY id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([{"id": r[0], "title": r[1], "done": r[2]} for r in rows])


@app.route("/todos", methods=["POST"])
def add_todo():
    title = request.get_json().get("title", "")
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO todos (title) VALUES (%s) RETURNING id", (title,))
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify(id=new_id, title=title), 201


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
def loi(
