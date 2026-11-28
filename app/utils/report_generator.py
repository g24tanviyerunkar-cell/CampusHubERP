from app.utils.generators import student_report, faculty_report, course_report
from app.utils.file_manager import ReportWriter


def generate_reports():

    with ReportWriter("reports/You.txt") as report:
        for student in student_report():
            report.write(student + "\n")

    with ReportWriter("reports/faculty.txt") as report:
        for faculty in faculty_report():
            report.write(faculty + "\n")

    with ReportWriter("reports/courses.txt") as report:
        for course in course_report():
            report.write(course + "\n")

    print("All reports generated successfully!")