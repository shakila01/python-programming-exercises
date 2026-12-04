students = {
    "Leila": [18, 15, 19],
    "Shakila": [20, 17, 18],
    "Anahid": [14, 16, 15]
}

name = input("Enter student name: ")

if name in students:
    grades = students[name]

    print("Grades:", grades)
    print("Minimum:", min(grades))
    print("Maximum:", max(grades))

    average = sum(grades) / len(grades)

    print("Average:", round(average, 2))

else:
    print("Student not found")