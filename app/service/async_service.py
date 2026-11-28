import asyncio

from app.service.student_service import students
from app.service.faculty_service import faculty_members
from app.service.course_service import courses
from app.service.enrollments_service import enrollments


async def load_students():
    await asyncio.sleep(1)
    print("Students loaded successfully!")
    return students


async def load_faculty():
    await asyncio.sleep(1)
    print("Faculty loaded successfully!")
    return faculty_members


async def load_courses():
    await asyncio.sleep(1)
    print("Courses loaded successfully!")
    return courses


async def load_enrollments():
    await asyncio.sleep(1)
    print("Enrollments loaded successfully!")
    return enrollments


async def load_all_data():
    results = await asyncio.gather(
        load_students(),
        load_faculty(),
        load_courses(),
        load_enrollments()
    )

    print("\nAll data loaded asynchronously!")

    return results