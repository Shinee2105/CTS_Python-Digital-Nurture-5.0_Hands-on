from flask import Flask, jsonify, request
import sqlite3
import requests

app = Flask(__name__)

DATABASE = "students.db"


def init_db():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS enrollments(
            student_id INTEGER,
            course_id INTEGER
        )
    """)

    conn.commit()
    conn.close()


init_db()


@app.route("/api/students", methods=["GET"])
def get_students():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    rows = cur.fetchall()

    conn.close()

    return jsonify(rows)


@app.route("/api/students/<int:id>/enroll", methods=["POST"])
def enroll_student(id):

    data = request.json

    course_id = data["course_id"]

    try:

        response = requests.get(
            f"http://127.0.0.1:5001/api/courses/{course_id}"
        )

    except requests.exceptions.ConnectionError:

        return jsonify(
            {
                "message":
                "Course Service is unavailable"
            }
        ),503

    if response.status_code != 200:

        return jsonify(
            {
                "message":
                "Course not found"
            }
        ),404

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute(
        "INSERT INTO enrollments VALUES(?,?)",
        (
            id,
            course_id
        )
    )

    conn.commit()

    conn.close()

    return jsonify(
        {
            "message":
            "Enrollment Successful"
        }
    )


if __name__ == "__main__":

    app.run(
        port=5002,
        debug=True
    )