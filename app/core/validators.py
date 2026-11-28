import re


def validate_email(email):
    pattern = r"^[\w.-]+@[\w.-]+\.\w+$"
    return bool(re.match(pattern, email))


def validate_student_id(student_id):
    pattern = r"^ST\d{3}$"
    return bool(re.match(pattern, student_id))


def validate_faculty_id(faculty_id):
    pattern = r"^FC\d{3}$"
    return bool(re.match(pattern, faculty_id))


def validate_course_code(course_code):
    pattern = r"^[A-Z]{2}\d{3}$"
    return bool(re.match(pattern, course_code))