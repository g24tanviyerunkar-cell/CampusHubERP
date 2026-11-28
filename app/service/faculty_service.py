from app.utils.decorators import log_function, time_function
faculty_members = []

@log_function
@time_function
def add_faculty(faculty):
    faculty_members.append(faculty)
    print("Faculty added successfully!")

def remove_faculty(faculty_id):
    for faculty in faculty_members:
        if faculty.faculty_id == faculty_id:
            faculty_members.remove(faculty)
            print("Faculty removed successfully!")
            return
    print("Faculty not found!")

@log_function
@time_function
def update_faculty(faculty_id, name, age, email, department):
    for faculty in faculty_members:
        if faculty.faculty_id == faculty_id:
            faculty.name = name
            faculty.age = age
            faculty.email = email
            faculty.department = department
            print("Faculty updated successfully!")
            return
    print("Faculty not found!")

@log_function
@time_function
def list_faculty():
    for faculty in faculty_members:
        faculty.display_details()