import asyncio

from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course

from app.service.student_service import students
from app.service.faculty_service import faculty_members
from app.service.course_service import courses

from app.service.enrollments_service import (
    enroll_student,
    list_enrollments,
    enrollments
)

from app.service.async_service import load_all_data

from app.utils.thread_manager import generate_all_reports
from app.utils.statistics import run_statistics
from app.utils.async_report_generator import generate_all_async_reports
from app.utils.serializers import export_data, import_data

from app.database.repository import (
    create_tables,
    add_student,
    add_faculty,
    add_course,
    add_enrollment,
    get_students,
    get_faculty,
    get_courses,
    get_enrollments
)


def main():

    # Create Student
    student = Student(
        "ST001",
        "Rahul Sharma",
        20,
        "rahul@gmail.com",
        "Computer Science"
    )

    # Create Faculty
    faculty = Faculty(
        "FC001",
        "Amit Verma",
        35,
        "amit@gmail.com",
        "Computer Science"
    )

    # Create Course
    course = Course(
        "CS101",
        "Python Programming",
        4
    )

    # Store records in service lists
    students.append(student)
    faculty_members.append(faculty)
    courses.append(course)

    # Student enrollment
    enroll_student(student, course)

    print("\n--- Enrollment Details ---")
    list_enrollments()

    # JSON Export
    print("\n--- JSON Data Export ---")
    export_data()

    # JSON Import
    print("\n--- JSON Data Import ---")
    imported_data = import_data()
    print("JSON data imported successfully!")

    # Create SQLite tables
    print("\n--- Database Setup ---")
    create_tables()

    # Save records in database
    print("\n--- Saving Database Records ---")
    add_student(student)
    add_faculty(faculty)
    add_course(course)
    add_enrollment(student.student_id, course.course_code)

    # Display database records
    print("\n--- Database Records ---")
    print("Total Students:", len(get_students()))
    print("Total Faculty:", len(get_faculty()))
    print("Total Courses:", len(get_courses()))
    print("Total Enrollments:", len(get_enrollments()))

    # Asynchronous data loading
    print("\n--- Asynchronous Data Loading ---")
    asyncio.run(load_all_data())

    # Display Student
    print("\n--- Student Details ---")
    student.display_details()

    # Display Faculty
    print("\n--- Faculty Details ---")
    faculty.display_details()

    # Display Course
    print("\n--- Course Details ---")
    course.display_details()

    # Automatic timestamps
    print("\n--- Automatic Timestamps ---")
    print("Student:", student.created_at)
    print("Faculty:", faculty.created_at)
    print("Course:", course.created_at)

    # Validation testing
    try:
        student.age = 15
    except ValueError as e:
        print("\nValidation Error:", e)

    try:
        student.email = "invalidemail"
    except ValueError as e:
        print("\nValidation Error:", e)

    try:
        student.name = ""
    except ValueError as e:
        print("\nValidation Error:", e)

    # Multithreading reports
    print("\n--- Multithreading Reports ---")
    generate_all_reports()

    # Asynchronous reports
    print("\n--- Asynchronous Reports ---")
    asyncio.run(generate_all_async_reports())

    # Multiprocessing statistics
    print("\n--- Multiprocessing Statistics ---")
    run_statistics(
        len(students),
        len(faculty_members),
        len(courses),
        len(enrollments)
    )


if __name__ == "__main__":
    main()