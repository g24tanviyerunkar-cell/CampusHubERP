from flask import Blueprint, request, jsonify
from app.database.db import SessionLocal
from app.database.models import EnrollmentDB, StudentDB, CourseDB

enrollment_api = Blueprint("enrollment_api", __name__)


@enrollment_api.route("/enrollments", methods=["GET"])
def get_enrollments():
    db = SessionLocal()
    try:
        records = db.query(EnrollmentDB).all()
        return jsonify([
            {
                "student_id": e.student_id,
                "course_code": e.course_code
            }
            for e in records
        ])
    finally:
        db.close()


@enrollment_api.route("/enrollments", methods=["POST"])
def add_enrollment():
    data = request.get_json() or {}

    student_id = data.get("student_id")
    course_code = data.get("course_code")

    if not student_id or not course_code:
        return jsonify({"error": "Student ID and course code are required"}), 400

    db = SessionLocal()
    try:
        student = db.query(StudentDB).filter_by(
            student_id=student_id
        ).first()

        course = db.query(CourseDB).filter_by(
            course_code=course_code
        ).first()

        if not student or not course:
            return jsonify({"error": "Student or course not found"}), 404

        existing = db.query(EnrollmentDB).filter_by(
            student_id=student_id,
            course_code=course_code
        ).first()

        if existing:
            return jsonify({"error": "Enrollment already exists"}), 409

        record = EnrollmentDB(
            student_id=student_id,
            course_code=course_code
        )

        db.add(record)
        db.commit()
        return jsonify({"message": "Enrollment added successfully"}), 201
    finally:
        db.close()


@enrollment_api.route("/enrollments", methods=["DELETE"])
def delete_enrollment():
    data = request.get_json() or {}

    db = SessionLocal()
    try:
        record = db.query(EnrollmentDB).filter_by(
            student_id=data.get("student_id"),
            course_code=data.get("course_code")
        ).first()

        if not record:
            return jsonify({"error": "Enrollment not found"}), 404

        db.delete(record)
        db.commit()
        return jsonify({"message": "Enrollment deleted successfully"})
    finally:
        db.close()