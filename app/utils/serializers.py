import json


def save_student_json(students, filename="data/student.json"):
    data = []

    for student in students:
        data.append({
            "student_id": student.student_id,
            "name": student.name,
            "age": student.age,
            "email": student.email,
            "department": student.department
        })

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Student data saved successfully!")


def save_faculty_json(faculty_members, filename="data/faculty.json"):
    data = []

    for faculty in faculty_members:
        data.append({
            "faculty_id": faculty.faculty_id,
            "name": faculty.name,
            "age": faculty.age,
            "email": faculty.email,
            "department": faculty.department
        })

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Faculty data saved successfully!")


def save_courses_json(courses, filename="data/courses.json"):
    data = []

    for course in courses:
        data.append({
            "course_code": course.course_code,
            "course_name": course.course_name,
            "credits": course.credits
        })

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Course data saved successfully!")


def save_enrollments_json(enrollments, filename="data/enrollments.json"):
    data = []

    for enrollment in enrollments:
        data.append({
            "student_id": enrollment["student"].student_id,
            "course_code": enrollment["course"].course_code
        })

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Enrollment data saved successfully!")

def load_student_json(filename="data/student.json"):
    with open(filename, "r") as file:
        data = json.load(file)
    print("Student data loaded successfully!")
    return data


def load_faculty_json(filename="data/faculty.json"):
    with open(filename, "r") as file:
        data = json.load(file)
    print("Faculty data loaded successfully!")
    return data


def load_courses_json(filename="data/courses.json"):
    with open(filename, "r") as file:
        data = json.load(file)
    print("Course data loaded successfully!")
    return data


def load_enrollments_json(filename="data/enrollments.json"):
    with open(filename, "r") as file:
        data = json.load(file)
    print("Enrollment data loaded successfully!")
    return data

def export_data():
    from app.service.student_service import students
    from app.service.faculty_service import faculty_members
    from app.service.course_service import courses
    from app.service.enrollments_service import enrollments

    save_student_json(students)
    save_faculty_json(faculty_members)
    save_courses_json(courses)
    save_enrollments_json(enrollments)

    print("\nAll data exported successfully!")


def import_data():
    return {
        "students": load_student_json(),
        "faculty": load_faculty_json(),
        "courses": load_courses_json(),
        "enrollments": load_enrollments_json()
    }