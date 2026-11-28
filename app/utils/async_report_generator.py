import asyncio

from app.utils.generators import (
    student_report,
    faculty_report,
    course_report
)

from app.utils.file_manager import ReportWriter


async def generate_student_report():
    await asyncio.sleep(1)

    with ReportWriter("reports/You.txt") as report:
        for student in student_report():
            report.write(student + "\n")

    print("Async Student Report Completed!")


async def generate_faculty_report():
    await asyncio.sleep(1)

    with ReportWriter("reports/faculty.txt") as report:
        for faculty in faculty_report():
            report.write(faculty + "\n")

    print("Async Faculty Report Completed!")


async def generate_course_report():
    await asyncio.sleep(1)

    with ReportWriter("reports/courses.txt") as report:
        for course in course_report():
            report.write(course + "\n")

    print("Async Course Report Completed!")


async def generate_all_async_reports():
    await asyncio.gather(
        generate_student_report(),
        generate_faculty_report(),
        generate_course_report()
    )

    print("All asynchronous reports generated!")
