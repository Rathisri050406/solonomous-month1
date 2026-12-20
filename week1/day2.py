scores = {"Rathi": 90, "Arun": 70, "Priya": 85, "Kavi": 55}
for name,score in scores.items():
    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "E"
    print(name,score,grade)