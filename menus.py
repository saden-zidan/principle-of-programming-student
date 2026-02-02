from models import Student

class Menu:
    def __init__(self, manager):
        self.manager = manager

    def show_main_menu(self):
        while True:
            print("\n=== Student Management System ===")
            print("1. Add student")
            print("2. View students")
            print("3. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_student_menu()
            elif choice == "2":
                self.view_students_menu()
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Try again.")

    def add_student_menu(self):
        student_id = input("Student ID: ")
        name = input("Name: ")
        age = input("Age: ")
        course = input("Course: ")

        student = Student(student_id, name, age, course)
        self.manager.add_student(student.to_dict())

        print("Student added successfully.")

    def view_students_menu(self):
        students = self.manager.get_students()

        if not students:
            print("No students found.")
            return

        print("\n--- Students List ---")
        for s in students:
            print(
                f"ID: {s['student_id']} | "
                f"Name: {s['name']} | "
                f"Age: {s['age']} | "
                f"Course: {s['course']}"
            )