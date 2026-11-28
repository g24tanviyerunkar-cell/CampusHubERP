def generate_id(prefix):
    count = 0

    def create_id():
        nonlocal count
        count += 1
        return f"{prefix}{count:03d}"

    return create_id


# Separate ID generators
student_id = generate_id("ST")
faculty_id = generate_id("FC")
course_id = generate_id("CS")