from app.service.student_service import students
from app.service.faculty_service import faculty_members
from app.service.course_service import courses


def student_report():
    for student in students:
        yield f"{student.student_id} | {student.name} | {student.age} | {student.email} | {student.department}"


def faculty_report():
    for faculty in faculty_members:
        yield f"{faculty.faculty_id} | {faculty.name} | {faculty.age} | {faculty.email} | {faculty.department}"


def course_report():
    for course in courses:
        yield f"{course.course_code} | {course.course_name} | {course.credits}"