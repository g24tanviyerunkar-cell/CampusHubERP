from flask import Blueprint, request, jsonify
from app.database.db import SessionLocal
from app.database.models import StudentDB

student_api = Blueprint("student_api", __name__)


@student_api.route("/students", methods=["GET"])
def get_students():
    db = SessionLocal()
    try:
        records = db.query(StudentDB).all()
        return jsonify([
            {
                "student_id": s.student_id,
                "name": s.name,
                "age": s.age,
                "email": s.email,
                "department": s.department
            }
            for s in records
        ])
    finally:
        db.close()


@student_api.route("/students", methods=["POST"])
def add_student():
    data = request.get_json() or {}

    if not data.get("student_id") or not data.get("name"):
        return jsonify({"error": "Student ID and name required"}), 400

    db = SessionLocal()
    try:
        existing = db.query(StudentDB).filter_by(
            student_id=data["student_id"]
        ).first()

        if existing:
            return jsonify({"error": "Student already exists"}), 409

        record = StudentDB(
            student_id=data["student_id"],
            name=data["name"],
            age=data.get("age"),
            email=data.get("email"),
            department=data.get("department")
        )

        db.add(record)
        db.commit()
        return jsonify({"message": "Student added successfully"}), 201
    finally:
        db.close()


@student_api.route("/students/<student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json() or {}
    db = SessionLocal()
    try:
        record = db.query(StudentDB).filter_by(
            student_id=student_id
        ).first()

        if not record:
            return jsonify({"error": "Student not found"}), 404

        for key in ["name", "age", "email", "department"]:
            if key in data:
                setattr(record, key, data[key])

        db.commit()
        return jsonify({"message": "Student updated successfully"})
    finally:
        db.close()


@student_api.route("/students/<student_id>", methods=["DELETE"])
def delete_student(student_id):
    db = SessionLocal()
    try:
        record = db.query(StudentDB).filter_by(
            student_id=student_id
        ).first()

        if not record:
            return jsonify({"error": "Student not found"}), 404

        db.delete(record)
        db.commit()
        return jsonify({"message": "Student deleted successfully"})
    finally:
        db.close()