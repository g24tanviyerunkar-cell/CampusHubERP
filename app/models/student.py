from app.models.person import BasePerson


class Student(BasePerson):

    def __init__(
        self,
        student_id,
        name,
        age,
        email,
        department
    ):
        super().__init__(name, age, email)

        self.student_id = student_id
        self.department = department

    def display_details(self):
        print("\n--- Student Details ---")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)
        print("Department:", self.department)

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "department": self.department,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }