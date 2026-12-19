# Name: Aastha Jha
# Roll No: 10020
# Unit: 1
# Question No: 1.3

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter details of Student", i + 1)

    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    marks = (
        int(input("Subject 1 marks: ")),
        int(input("Subject 2 marks: ")),
        int(input("Subject 3 marks: ")),
        int(input("Subject 4 marks: "))
    )

    students.append((roll, name, marks))

# Convert list into nested tuple
students = tuple(students)

results = []

for roll, name, marks in students:

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((name, total, percentage, grade))

    print("\nName:", name)
    print("Total Marks:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)

# Topper and Lowest Scorer
topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\nClass Topper:", topper[0])
print("Lowest Scorer:", lowest[0])

# Subject-wise Average
print("\nSubject-wise Average:")

for i in range(4):
    average = sum(student[2][i] for student in students) / n
    print("Subject", i + 1, "Average:", average)

# Students passing all subjects
passed = 0

for student in students:
    if all(mark >= 40 for mark in student[2]):
        passed += 1

print("\nStudents passing all subjects:", passed)

# Ranking
ranking = sorted(results, key=lambda x: x[2], reverse=True)

print("\nStudent Ranking:")

for student in ranking:
    print(student[0], "-", student[2], "%")