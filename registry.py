from validators import validate_name, validate_email, validate_age


class Registry:
    def __init__(self):
        self.students = []
        self.next_id = 1

    def register(self, name, email, age):
        if not validate_name(name):
            raise ValueError("Invalid name")
        if not validate_email(email):
            raise ValueError("Invalid email")
        if not validate_age(age):
            raise ValueError("Age must be between 16 and 60")
        if self.find_by_email(email) is not None:
            raise ValueError("Email already registered")

        student = {
            "id": self.next_id,
            "name": name.strip(),
            "email": email.lower(),
            "age": age,
        }
        self.students.append(student)
        self.next_id += 1
        return student

    def find_by_email(self, email):
        for student in self.students:
            if student["email"] == email.lower():
                return student
        return None

    def remove(self, email):
        student = self.find_by_email(email)
        if student is None:
            return False
        self.students.remove(student)
        return True

    def count(self):
        return len(self.students)

    def average_age(self):
        if not self.students:
            return 0
        total = sum(s["age"] for s in self.students)
        return total / len(self.students)
