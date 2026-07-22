from extensions import db
from flask import Flask, jsonify
from flask_migrate import Migrate

from config import Config



def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    from courses.routes import courses_bp
    app.register_blueprint(courses_bp)

    from courses.models import Department, Course, Student, Enrollment

    Migrate(app, db)

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(500)
    def server_error(error):
        return jsonify({"error": "Internal server error"}), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run()