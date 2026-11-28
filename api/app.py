from flask import Flask, jsonify

from api.student import student_api
from api.faculty import faculty_api
from api.courses import course_api
from api.enrollments import enrollment_api

# Create Flask application
app = Flask(__name__)

# Register API routes
app.register_blueprint(student_api)
app.register_blueprint(faculty_api)
app.register_blueprint(course_api)
app.register_blueprint(enrollment_api)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to CampusHub ERP API",
        "status": "Running"
    })


if __name__ == "__main__":
    app.run(debug=True)