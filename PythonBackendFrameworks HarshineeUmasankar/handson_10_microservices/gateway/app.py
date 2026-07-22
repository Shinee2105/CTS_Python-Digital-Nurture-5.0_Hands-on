from flask import Flask, request
import requests

app = Flask(__name__)

COURSE_SERVICE = "http://127.0.0.1:5001"
STUDENT_SERVICE = "http://127.0.0.1:5002"


@app.route("/api/courses", methods=["GET","POST"])
def courses():

    response = requests.request(
        request.method,
        COURSE_SERVICE + "/api/courses",
        json=request.get_json(silent=True)
    )

    return (
        response.content,
        response.status_code,
        response.headers.items()
    )


@app.route("/api/courses/<path:path>", methods=["GET"])
def course(path):

    response = requests.request(
        request.method,
        f"{COURSE_SERVICE}/api/courses/{path}"
    )

    return (
        response.content,
        response.status_code,
        response.headers.items()
    )


@app.route("/api/students", methods=["GET"])
def students():

    response = requests.request(
        request.method,
        STUDENT_SERVICE + "/api/students"
    )

    return (
        response.content,
        response.status_code,
        response.headers.items()
    )


@app.route("/api/students/<path:path>/enroll", methods=["POST"])
def enroll(path):

    response = requests.request(
        request.method,
        f"{STUDENT_SERVICE}/api/students/{path}/enroll",
        json=request.get_json()
    )

    return (
        response.content,
        response.status_code,
        response.headers.items()
    )


if __name__ == "__main__":

    app.run(
        port=5000,
        debug=True
    )