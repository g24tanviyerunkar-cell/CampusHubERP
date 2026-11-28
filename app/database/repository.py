from app.database.db import SessionLocal, Base, engine

from app.database.models import (
    StudentDB,
    FacultyDB,
    CourseDB,
    EnrollmentDB
)


# STUDENT CRUD

def add_student(student):
    db = SessionLocal()
    try:
        existing = db.query(StudentDB).filter_by(
            student_id=student.student_id
        ).first()

        if existing:
            print("Student already exists!")
            return

        record = StudentDB(
            student_id=student.student_id,
            name=student.name,
            age=student.age,
            email=student.email,
            department=student.department
        )

        db.add(record)
        db.commit()
        print("Student saved to database!")

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_students():
    db = SessionLocal()
    try:
        return db.query(StudentDB).all()
    finally:
        db.close()


def delete_student(student_id):
    db = SessionLocal()
    try:
        record = db.query(StudentDB).filter_by(
            student_id=student_id
        ).first()

        if record:
            db.delete(record)
            db.commit()
            print("Student deleted!")
        else:
            print("Student not found!")
    finally:
        db.close()


# FACULTY CRUD

def add_faculty(faculty):
    db = SessionLocal()
    try:
        existing = db.query(FacultyDB).filter_by(
            faculty_id=faculty.faculty_id
        ).first()

        if existing:
            print("Faculty already exists!")
            return

        record = FacultyDB(
            faculty_id=faculty.faculty_id,
            name=faculty.name,
            age=faculty.age,
            email=faculty.email,
            department=faculty.department
        )

        db.add(record)
        db.commit()
        print("Faculty saved to database!")

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_faculty():
    db = SessionLocal()
    try:
        return db.query(FacultyDB).all()
    finally:
        db.close()


def delete_faculty(faculty_id):
    db = SessionLocal()
    try:
        record = db.query(FacultyDB).filter_by(
            faculty_id=faculty_id
        ).first()

        if record:
            db.delete(record)
            db.commit()
            print("Faculty deleted!")
        else:
            print("Faculty not found!")
    finally:
        db.close()


# COURSE CRUD

def add_course(course):
    db = SessionLocal()
    try:
        existing = db.query(CourseDB).filter_by(
            course_code=course.course_code
        ).first()

        if existing:
            print("Course already exists!")
            return

        record = CourseDB(
            course_code=course.course_code,
            course_name=course.course_name,
            credits=course.credits
        )

        db.add(record)
        db.commit()
        print("Course saved to database!")

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_courses():
    db = SessionLocal()
    try:
        return db.query(CourseDB).all()
    finally:
        db.close()


def delete_course(course_code):
    db = SessionLocal()
    try:
        record = db.query(CourseDB).filter_by(
            course_code=course_code
        ).first()

        if record:
            db.delete(record)
            db.commit()
            print("Course deleted!")
        else:
            print("Course not found!")
    finally:
        db.close()


# ENROLLMENT CRUD

def add_enrollment(student_id, course_code):
    db = SessionLocal()
    try:
        existing = db.query(EnrollmentDB).filter_by(
            student_id=student_id,
            course_code=course_code
        ).first()

        if existing:
            print("Enrollment already exists!")
            return

        record = EnrollmentDB(
            student_id=student_id,
            course_code=course_code
        )

        db.add(record)
        db.commit()
        print("Enrollment saved to database!")

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def get_enrollments():
    db = SessionLocal()
    try:
        return db.query(EnrollmentDB).all()
    finally:
        db.close()


# CREATE DATABASE TABLES

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

# SEARCH OPERATIONS

def get_student(student_id):
    db = SessionLocal()
    try:
        return db.query(StudentDB).filter_by(
            student_id=student_id
        ).first()
    finally:
        db.close()


def get_faculty_by_id(faculty_id):
    db = SessionLocal()
    try:
        return db.query(FacultyDB).filter_by(
            faculty_id=faculty_id
        ).first()
    finally:
        db.close()


def get_course(course_code):
    db = SessionLocal()
    try:
        return db.query(CourseDB).filter_by(
            course_code=course_code
        ).first()
    finally:
        db.close()


# UPDATE OPERATIONS

def update_student(student_id, name, age, email, department):
    db = SessionLocal()
    try:
        record = db.query(StudentDB).filter_by(
            student_id=student_id
        ).first()

        if not record:
            print("Student not found!")
            return

        record.name = name
        record.age = age
        record.email = email
        record.department = department

        db.commit()
        print("Student updated successfully!")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def update_faculty(faculty_id, name, age, email, department):
    db = SessionLocal()
    try:
        record = db.query(FacultyDB).filter_by(
            faculty_id=faculty_id
        ).first()

        if not record:
            print("Faculty not found!")
            return

        record.name = name
        record.age = age
        record.email = email
        record.department = department

        db.commit()
        print("Faculty updated successfully!")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def update_course(course_code, course_name, credits):
    db = SessionLocal()
    try:
        record = db.query(CourseDB).filter_by(
            course_code=course_code
        ).first()

        if not record:
            print("Course not found!")
            return

        record.course_name = course_name
        record.credits = credits

        db.commit()
        print("Course updated successfully!")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


# ENROLLMENT DELETE AND UPDATE

def delete_enrollment(enrollment_id):
    db = SessionLocal()
    try:
        record = db.query(EnrollmentDB).filter_by(
            id=enrollment_id
        ).first()

        if record:
            db.delete(record)
            db.commit()
            print("Enrollment deleted successfully!")
        else:
            print("Enrollment not found!")
    finally:
        db.close()


def update_enrollment(enrollment_id, student_id, course_code):
    db = SessionLocal()
    try:
        record = db.query(EnrollmentDB).filter_by(
            id=enrollment_id
        ).first()

        if not record:
            print("Enrollment not found!")
            return

        record.student_id = student_id
        record.course_code = course_code

        db.commit()
        print("Enrollment updated successfully!")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()