from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

DATABASE = "courses.db"


def init_db():
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS courses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            code TEXT
        )
    """)

    conn.commit()
    conn.close()


init_db()


@app.route("/api/courses", methods=["GET"])
def get_courses():

    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    cur.execute("SELECT * FROM courses")

    rows = cur.fetchall()

    conn.close()

    return jsonify(rows)


@app.route("/api/courses/<int:id>", methods=["GET"])
def get_course(id):

    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM courses WHERE id=?",
        (id,)
    )

    row = cur.fetchone()

    conn.close()

    if row:

        return jsonify(
            {
                "id": row[0],
                "name": row[1],
                "code": row[2]
            }
        )

    return jsonify(
        {
            "message": "Course not found"
        }
    ),404


@app.route("/api/courses", methods=["POST"])
def create_course():

    data = request.json

    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO courses(name,code) VALUES(?,?)",
        (
            data["name"],
            data["code"]
        )
    )

    conn.commit()

    conn.close()

    return jsonify(
        {
            "message":"Course Created"
        }
    ),201


if __name__ == "__main__":

    app.run(
        port=5001,
        debug=True
    )