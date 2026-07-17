

students = []

#Add Student
def add_student():
    name = input("enter student name: ")
    course_name  = input("enter course name; ")
    marks = int(input("enter marks: "))

    student = {
        "name" : name,
        "course_name" : course_name,
        "marks" : marks
    }

    students.append(student)
    print("student information added successfully")


# Calculate Grade
def calculate_grade(marks):
    if marks >= 80:
        return "A+"
    elif marks >= 70:
        return "A"
    elif marks >= 60:
        return "A-"
    elif marks >= 50:
        return "B"
    elif marks >= 40:
        return "C"
    elif marks >= 33:
        return "D"
    else:
        return "F"



def show_student():

    if len(students) == 0:
        print("no students found")
        return

    print("Student list")

    for student in students:
        grade = calculate_grade(student["marks"])
        print(f"Name : {student['name']}")
        print(f"Name : {student['course_name']}")
        print(f"Marks: {student['marks']}")
        print(f"Grade: {grade}")
        print("------------------------")
    print()


#find topper
def find_topper():

    if len(students) == 0:
        print("no students found")
        return

    topper = students[0]


    for student in students:
        if topper['marks'] > student['marks']:
            topper == students

    grade = calculate_grade(topper["marks"])
    print("topper information")
    print(f"Name : {topper['name']}")
    print(f"Name : {topper['course_name']}")
    print(f"Marks: {topper['marks']}")
    print(f"Grade: {grade}")
    print("------------------------")


while True:
    print("Student Grade Management System ")
    print("1.Add Student")
    print("2.Show Student")
    print("3.Find Topper")
    print("4.exit")


    choice = input("enter your choice: ")

    if choice == '1':
        add_student()

    elif choice == "2":
        show_student()

    elif choice == "3":
        find_topper()

    elif choice == "4":
        print("Thank you")
        break

    else:
        print("Please enter valid choice")