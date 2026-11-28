from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course


class EntityFactory:

    @staticmethod
    def create_student(student_id, name, age, email, department):
        return Student(
            student_id, name, age, email, department
        )

    @staticmethod
    def create_faculty(faculty_id, name, age, email, department):
        return Faculty(
            faculty_id, name, age, email, department
        )

    @staticmethod
    def create_course(course_code, course_name, credits):
        return Course(
            course_code, course_name, credits
        )