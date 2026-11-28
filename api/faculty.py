from flask import Blueprint, request, jsonify
from app.database.db import SessionLocal
from app.database.models import FacultyDB

faculty_api = Blueprint("faculty_api", __name__)


@faculty_api.route("/faculty", methods=["GET"])
def get_faculty():
    db = SessionLocal()
    try:
        records = db.query(FacultyDB).all()
        return jsonify([
            {
                "faculty_id": f.faculty_id,
                "name": f.name,
                "age": f.age,
                "email": f.email,
                "department": f.department
            }
            for f in records
        ])
    finally:
        db.close()


@faculty_api.route("/faculty", methods=["POST"])
def add_faculty():
    data = request.get_json() or {}

    if not data.get("faculty_id") or not data.get("name"):
        return jsonify({"error": "Faculty ID and name are required"}), 400

    db = SessionLocal()
    try:
        existing = db.query(FacultyDB).filter_by(
            faculty_id=data["faculty_id"]
        ).first()

        if existing:
            return jsonify({"error": "Faculty already exists"}), 409

        record = FacultyDB(
            faculty_id=data["faculty_id"],
            name=data["name"],
            age=data.get("age"),
            email=data.get("email"),
            department=data.get("department")
        )

        db.add(record)
        db.commit()
        return jsonify({"message": "Faculty added successfully"}), 201
    finally:
        db.close()


@faculty_api.route("/faculty/<faculty_id>", methods=["PUT"])
def update_faculty(faculty_id):
    data = request.get_json() or {}
    db = SessionLocal()
    try:
        record = db.query(FacultyDB).filter_by(
            faculty_id=faculty_id
        ).first()

        if not record:
            return jsonify({"error": "Faculty not found"}), 404

        for key in ["name", "age", "email", "department"]:
            if key in data:
                setattr(record, key, data[key])

        db.commit()
        return jsonify({"message": "Faculty updated successfully"})
    finally:
        db.close()


@faculty_api.route("/faculty/<faculty_id>", methods=["DELETE"])
def delete_faculty(faculty_id):
    db = SessionLocal()
    try:
        record = db.query(FacultyDB).filter_by(
            faculty_id=faculty_id
        ).first()

        if not record:
            return jsonify({"error": "Faculty not found"}), 404

        db.delete(record)
        db.commit()
        return jsonify({"message": "Faculty deleted successfully"})
    finally:
        db.close()