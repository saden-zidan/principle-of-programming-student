from storage import Storage


class Manager:
    def __init__(self):
        self.storage = Storage()
        self.students = self.storage.load_data()

    def add_student(self, student):
        self.students.append(student)
        self.storage.save_data(self.students)

    def get_students(self):
        return self.students