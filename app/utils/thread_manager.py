import threading

from app.utils.generators import (
    student_report,
    faculty_report,
    course_report
)

from app.utils.file_manager import ReportWriter


def generate_student_report():
    print("Generating Student Report...")
    with ReportWriter("reports/You.txt") as report:
        for student in student_report():
            report.write(student + "\n")
    print("Student Report Completed!")


def generate_faculty_report():
    print("Generating Faculty Report...")
    with ReportWriter("reports/faculty.txt") as report:
        for faculty in faculty_report():
            report.write(faculty + "\n")
    print("Faculty Report Completed!")


def generate_course_report():
    print("Generating Course Report...")
    with ReportWriter("reports/courses.txt") as report:
        for course in course_report():
            report.write(course + "\n")
    print("Course Report Completed!")


def generate_all_reports():
    t1 = threading.Thread(target=generate_student_report)
    t2 = threading.Thread(target=generate_faculty_report)
    t3 = threading.Thread(target=generate_course_report)

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("All Reports Generated Successfully!")