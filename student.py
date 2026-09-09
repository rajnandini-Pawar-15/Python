students = []


def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    marks = float(input("Enter student marks: "))

    student = {
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")


def display_students():
    if len(students) == 0:
        print("No students found.")
        return

    print("\n----- Student List -----")

    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i}")
        print("Name  :", student["name"])
        print("Age   :", student["age"])
        print("Marks :", student["marks"])


def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print("\nStudent Found!")
            print("Name  :", student["name"])
            print("Age   :", student["age"])
            print("Marks :", student["marks"])
            return

    print("Student not found.")


def calculate_average():
    if len(students) == 0:
        print("No students available.")
        return

    total = 0

    for student in students:
        total += student["marks"]

    average = total / len(students)

    print("Average marks:", average)


def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")


while True:
    print("\n==============================")
    print("     STUDENT MANAGEMENT")
    print("==============================")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Calculate Average Marks")
    print("5. Delete Student")
    print("6. Exit")
    print("==============================")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_average()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Please try again.")
