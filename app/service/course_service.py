from app.utils.decorators import log_function, time_function
courses = []


def add_course(course):
    courses.append(course)
    print("Course added successfully!")

@log_function
@time_function
def remove_course(course_code):
    for course in courses:
        if course.course_code == course_code:
            courses.remove(course)
            print("Course removed successfully!")
            return

    print("Course not found!")


@log_function
@time_function
def update_course(course_code, course_name, credits):
    for course in courses:
        if course.course_code == course_code:
            course.course_name = course_name
            course.credits = credits
            print("Course updated successfully!")
            return

    print("Course not found!")

@log_function
@time_function
def list_courses():
    for course in courses:
        course.display_details()