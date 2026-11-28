enrollments = []


def enroll_student(student, course):
    enrollment = {
        "student": student,
        "course": course
    }

    enrollments.append(enrollment)
    print("Student enrolled successfully!")


def remove_enrollment(student_id, course_code):
    for enrollment in enrollments:
        if (enrollment["student"].student_id == student_id
                and enrollment["course"].course_code == course_code):

            enrollments.remove(enrollment)
            print("Enrollment removed successfully!")
            return

    print("Enrollment not found!")


def list_enrollments():
    for enrollment in enrollments:
        print(
            enrollment["student"].name,
            "-",
            enrollment["course"].course_name
        )