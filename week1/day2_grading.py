students = {
    "Rathi": [90, 85, 88],
    "Arun": [70, 65, 75],
    "Priya": [85, 92, 80],
    "Kavi": [55, 60, 50],
}
highest = 0
topper = ""
for name, marks in students.items():
    if len(marks) == 0:
        print("No marks for", name)
        continue 
    print(name, marks)
    total = 0
    valid = True
    for mark in marks:                   # 4 spaces
        if mark < 0 or mark > 100:       # 8 spaces
            valid = False                # 12 spaces
        else:
            total += mark                # 12 spaces (optional)
    if not valid:                        # 4 spaces, loop-ku veliya
        print("Invalid marks for", name)
        continue
    average = total / len(marks)
    print(f"Total marks for {name}: {total}")
    print(f"Average marks for {name}: {average:.2f}")
    if average >= 90:
        grade = "A"
    elif average >= 75:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "F"
    print(f"Grade for {name}: {grade}")
    if average > highest:
        highest = average
        topper = name
print(f"Topper: {topper} with average marks: {highest:.2f}")
names = ["Rathi", "Arun", "Rathi", "Kavi"]
unique = set(names)
print("Unique students:", len(unique))
    