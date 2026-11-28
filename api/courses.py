from flask import Blueprint, request, jsonify
from app.database.db import SessionLocal
from app.database.models import CourseDB

course_api = Blueprint("course_api", __name__)


@course_api.route("/courses", methods=["GET"])
def get_courses():
    db = SessionLocal()
    try:
        records = db.query(CourseDB).all()
        return jsonify([
            {
                "course_code": c.course_code,
                "course_name": c.course_name,
                "credits": c.credits
            }
            for c in records
        ])
    finally:
        db.close()


@course_api.route("/courses", methods=["POST"])
def add_course():
    data = request.get_json() or {}

    if not data.get("course_code") or not data.get("course_name"):
        return jsonify({"error": "Course code and name are required"}), 400

    db = SessionLocal()
    try:
        existing = db.query(CourseDB).filter_by(
            course_code=data["course_code"]
        ).first()

        if existing:
            return jsonify({"error": "Course already exists"}), 409

        record = CourseDB(
            course_code=data["course_code"],
            course_name=data["course_name"],
            credits=data.get("credits")
        )

        db.add(record)
        db.commit()
        return jsonify({"message": "Course added successfully"}), 201
    finally:
        db.close()


@course_api.route("/courses/<course_code>", methods=["PUT"])
def update_course(course_code):
    data = request.get_json() or {}
    db = SessionLocal()
    try:
        record = db.query(CourseDB).filter_by(
            course_code=course_code
        ).first()

        if not record:
            return jsonify({"error": "Course not found"}), 404

        for key in ["course_name", "credits"]:
            if key in data:
                setattr(record, key, data[key])

        db.commit()
        return jsonify({"message": "Course updated successfully"})
    finally:
        db.close()


@course_api.route("/courses/<course_code>", methods=["DELETE"])
def delete_course(course_code):
    db = SessionLocal()
    try:
        record = db.query(CourseDB).filter_by(
            course_code=course_code
        ).first()

        if not record:
            return jsonify({"error": "Course not found"}), 404

        db.delete(record)
        db.commit()
        return jsonify({"message": "Course deleted successfully"})
    finally:
        db.close()