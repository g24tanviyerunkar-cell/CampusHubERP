from app.database.repository import (
    add_student,
    get_student,
    update_student,
    delete_student,
    add_faculty,
    get_faculty_by_id,
    update_faculty,
    delete_faculty,
    add_course,
    get_course,
    update_course,
    delete_course
)

from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course


def test_student_crud():
    student = Student(
        "ST099", "Test Student", 20,
        "test99@gmail.com", "Computer Science"
    )

    add_student(student)
    assert get_student("ST099") is not None

    update_student(
        "ST099", "Updated Student", 21,
        "updated99@gmail.com", "IT"
    )

    assert get_student("ST099").name == "Updated Student"

    delete_student("ST099")
    assert get_student("ST099") is None


def test_faculty_crud():
    faculty = Faculty(
        "FC099", "Test Faculty", 35,
        "faculty99@gmail.com", "Computer Science"
    )

    add_faculty(faculty)
    assert get_faculty_by_id("FC099") is not None

    update_faculty(
        "FC099", "Updated Faculty", 36,
        "updatedfaculty@gmail.com", "IT"
    )

    assert get_faculty_by_id("FC099").name == "Updated Faculty"

    delete_faculty("FC099")
    assert get_faculty_by_id("FC099") is None


def test_course_crud():
    course = Course("CS999", "Test Course", 4)

    add_course(course)
    assert get_course("CS999") is not None

    update_course("CS999", "Updated Course", 5)

    assert get_course("CS999").course_name == "Updated Course"

    delete_course("CS999")
    assert get_course("CS999") is None