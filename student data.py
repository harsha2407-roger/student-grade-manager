students = {}

def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    students[name] = marks

    print("Student added successfully!")

def display_students():
    if len(students) == 0:
        print("No student records found")
        return

    print("\nStudent Records")

    for name, marks in students.items():
        print(name, "-", marks)
def calculate_average():
    if len(students) == 0:
        print("No student records found")
        return

    total = sum(students.values())
    average = total / len(students)

    print("Average Marks =", average)

# Function to find topper
def find_topper():
    if len(students) == 0:
        print("No student records found")
        return

    topper = max(students, key=students.get)

    print("Topper:", topper)
    print("Marks:", students[topper])
# Main Program
while True:

    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Calculate Average")
    print("4. Find Topper")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        find_topper()

    elif choice == "5":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")git init