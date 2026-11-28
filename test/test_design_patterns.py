from app.database.db import Database
from app.utils.factory import EntityFactory


def test_singleton_pattern():
    first = Database()
    second = Database()

    assert first is second


def test_student_factory():
    student = EntityFactory.create_student(
        "ST099",
        "Test Student",
        20,
        "test@gmail.com",
        "Computer Science"
    )

    assert student.student_id == "ST099"
    assert student.name == "Test Student"


def test_faculty_factory():
    faculty = EntityFactory.create_faculty(
        "FC099",
        "Test Faculty",
        35,
        "faculty@gmail.com",
        "Computer Science"
    )

    assert faculty.faculty_id == "FC099"


def test_course_factory():
    course = EntityFactory.create_course(
        "CS999",
        "Testing Python",
        4
    )

    assert course.course_code == "CS999"