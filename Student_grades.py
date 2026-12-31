student_grades = {}

while True:
    print("\n1. Add a student")
    print("2. Update a grade")
    print("3. Print all grades")
    print("4. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        name = input("Enter student name: ").strip()
        if not name:
            print("Please enter a name.")
        elif name in student_grades:
            print("Student already exists. Use option 2 to update the grade.")
        else:
            grade = input("Enter grade: ").strip()
            if grade:
                student_grades[name] = grade
                print("Student added.")
            else:
                print("Please enter a grade.")

    elif choice == "2":
        name = input("Enter student name: ").strip()
        if name in student_grades:
            grade = input("Enter new grade: ").strip()
            if grade:
                student_grades[name] = grade
                print("Grade updated.")
            else:
                print("Please enter a grade.")
        else:
            print("Student not found.")

    elif choice == "3":
        if student_grades:
            for name, grade in student_grades.items():
                print(f"{name}: {grade}")
        else:
            print("No students added yet.")

    elif choice == "4":
        break

    else:
        print("Please choose an option from 1 to 4.")
