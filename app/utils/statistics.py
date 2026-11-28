from multiprocessing import Process


def calculate_statistics(student_count, faculty_count, course_count, enrollment_count):
    print("\n--- Overall Statistics ---")
    print("Total Students:", student_count)
    print("Total Faculty:", faculty_count)
    print("Total Courses:", course_count)
    print("Total Enrollments:", enrollment_count)


def run_statistics(student_count, faculty_count, course_count, enrollment_count):
    process = Process(
        target=calculate_statistics,
        args=(student_count, faculty_count, course_count, enrollment_count)
    )

    process.start()
    process.join()