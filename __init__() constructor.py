
class Student:
    # Constructor
    def __init__(self, name, roll_no, course, marks):
        self.name = name
        self.roll_no = roll_no
        self.course = course
        self.marks = marks

    # Display student details
    def display(self):
        print("\n----- Student Details -----")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Course:", self.course)
        print("Marks:", self.marks)

    # Check result
    def result(self):
        if self.marks >= 35:
            print("Result: PASS")
        else:
            print("Result: FAIL")


# Creating objects
student1 = Student("Sanjana", 101, "BCA", 85)
student2 = Student("Rahul", 102, "BCA", 28)

student1.display()
student1.result()

student2.display()
student2.result()
