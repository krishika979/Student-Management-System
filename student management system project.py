class Student:
    def __init__(self, s_id, name, age, marks):
        self.s_id = s_id
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("student ID:", self.s_id)
        print("name:", self.name)
        print("age:", self.age)
        print("marks:", self.marks)


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_students(self):
        s_id = input("enter student id: ")
        name = input("enter the name: ")
        age = int(input("enter the age: "))
        marks = float(input("enter the marks: "))
        student = Student(s_id, name, age, marks)
        self.students.append(student)
        print("added successfully!")

    def view_students(self):
        if len(self.students) == 0:
            print("No students found. Please add a student first.")
        else:
            for student in self.students:
                student.display()

    def search_student(self):
        s_id = input("enter student id: ")
        for student in self.students:
            if student.s_id == s_id:
                print("Student found!")
                student.display()
                return
        

    def update_marks(self):
        s_id = input("enter student id: ")
        for student in self.students:
            if student.s_id == s_id:
                new_marks = float(input("enter new marks: "))
                student.marks = new_marks
                print("Marks updated successfully!")
                return
        
    def delete_student(self):
        s_id = input("enter student id: ")
        for student in self.students:
            if student.s_id == s_id:
                self.students.remove(student)
                print("Student deleted successfully!")
                return
        
    def display_topper(self):
        if len(self.students) == 0:
            print("No students available yet. Add a student first.")
        else:
            topper = self.students[0]
            for student in self.students:
                if student.marks > topper.marks:
                    topper = student

            print("\nTopper Details")
            topper.display()


sms = StudentManagementSystem()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Display Topper")
    print("7. Exit")

    choice = int(input("Enter Your Choice : "))

    if choice == 1:
        sms.add_students()
    elif choice == 2:
        sms.view_students()
    elif choice == 3:
        sms.search_student()
    elif choice == 4:
        sms.update_marks()
    elif choice == 5:
        sms.delete_student()
    elif choice == 6:
        sms.display_topper()
    elif choice == 7:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")

