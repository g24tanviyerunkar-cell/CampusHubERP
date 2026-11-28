from app.utils.decorators import log_function, time_function
students = []

@log_function
@time_function
def add_student(student):
    students.append(student)
    print("Student added successfully!")

@log_function
@time_function
def remove_student(student_id):
    for student in students:
        if student.student_id == student_id:
            students.remove(student)
            print("Student removed successfully!")
            return
    print("Student not found!")

@log_function
@time_function
def update_student(student_id, name, age, email, department):
    for student in students:
        if student.student_id == student_id:
            student.name = name
            student.age = age
            student.email = email
            student.department = department
            print("Student updated successfully!")
            return
    print("Student not found!")

@log_function
@time_function
def list_students():
    for student in students:
        student.display_details()

@log_function
@time_function
def list_student_names_uppercase():
    names = map(lambda student: student.name.upper(), students)

    for name in names:
        print(name)

@log_function
@time_function
def list_students_by_department(department):
    result = filter(
        lambda student: student.department == department,
        students
    )

    for student in result:
        student.display_details()

@log_function
@time_function
def list_students_sorted_by_name():
    result = sorted(students, key=lambda student: student.name)

    for student in result:
        student.display_details()
