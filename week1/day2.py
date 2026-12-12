
students = {}

grades = set()

while True:
    try:
        n = int(input("Enter the number of students: "))

        if n < 1:
            print("Please enter at least 1 student.")
            continue

        break

    except ValueError:
        print("Invalid input! Enter numbers only.")

for i in range(n):

    print("\nEnter details for Student", i + 1)

    name = input("Enter student name: ").strip()

    while not name or name in students:
        if not name:
            print("Name cannot be empty.")
        else:
            print("Student name already exists.")

        name = input("Enter another student name: ").strip()

    marks = []

    for j in range(3):

        while True:
            try:
                mark = int(input(f"Enter mark for Subject {j + 1}: "))

                if mark < 0 or mark > 100:
                    print("Invalid mark! Enter marks between 0 and 100.")
                    continue

                break

            except ValueError:
                print("Invalid input! Please enter numbers only.")

        marks.append(mark)

    marks_tuple = tuple(marks)

    total = sum(marks_tuple)

    average = total / 3

    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    students[name] = {
        "marks": marks_tuple,
        "total": total,
        "average": average,
        "grade": grade
    }

    grades.add(grade)

print("\n========== STUDENT RESULTS ==========")

for name, details in students.items():
    print("\nStudent Name:", name)
    print("Marks:", details["marks"])
    print("Total Marks:", details["total"])
    print("Average:", round(details["average"], 2))
    print("Grade:", details["grade"])

print("\n========== UNIQUE GRADES ==========")

print(sorted(grades))

print("\nGrading System Completed Successfully!")
