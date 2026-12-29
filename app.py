"""SmartCampus Ticket Service supplied to students; no changes required."""
import os
from flask import Flask, jsonify, request
import psycopg
from psycopg.rows import dict_row

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "1.0.0")

def connect():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "db"),
        dbname=os.getenv("DB_NAME", "campus"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", ""),
        connect_timeout=3,
        row_factory=dict_row,
    )

def initialize(conn):
    # Lab-sized database. Serialize schema creation across replicas.
    with conn.transaction():
        conn.execute("SELECT pg_advisory_xact_lock(731025)")
        conn.execute("""CREATE TABLE IF NOT EXISTS tickets (
            id SERIAL PRIMARY KEY,
            student_id INTEGER NOT NULL CHECK (student_id > 0),
            title VARCHAR(200) NOT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'OPEN'
        )""")

@app.errorhandler(psycopg.Error)
def database_error(_error):
    app.logger.error("Database operation failed")
    return jsonify(error="Database unavailable"), 503

@app.get("/health")
def health():
    with connect() as conn:
        initialize(conn)
    return jsonify(status="ok")

@app.get("/version")
def version():
    return jsonify(version=VERSION, pod=os.getenv("HOSTNAME", "local"))

@app.get("/tickets")
def list_tickets():
    with connect() as conn:
        initialize(conn)
        rows = conn.execute(
            "SELECT id, student_id, title, status FROM tickets ORDER BY id"
        ).fetchall()
    return jsonify(rows)

@app.post("/tickets")
def create_ticket():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Expected a JSON object"), 400
    sid, title = data.get("student_id"), data.get("title")
    if type(sid) is not int or not 0 < sid <= 2147483647:
        return jsonify(error="student_id must be a positive integer"), 400
    if not isinstance(title, str) or not 1 <= len(title.strip()) <= 200 or "\x00" in title:
        return jsonify(error="title must contain 1 to 200 characters"), 400
    with connect() as conn:
        initialize(conn)
        ticket = conn.execute(
            """INSERT INTO tickets(student_id, title) VALUES (%s, %s)
               RETURNING id, student_id, title, status""",
            (sid, title.strip()),
        ).fetchone()
    return jsonify(ticket), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
