# Name: Aastha Jha
# Roll Number: 10020
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Creating Student Dataset

data = {
    "Name": [
        "Aman", "Rahul", "Aastha", "Priya", "Rohit",
        "Neha", "Karan", "Pooja", "Arjun", "Simran",
        "Riya", "Vikas", "Anjali", "Mohit", "Sneha",
        "Varun", "Kavya", "Aditya", "Isha", "Rohan"
    ],

    "Python": [
        85, 90, 95, 70, 65, 80, 75, 88, 92, 78,
        82, 68, 91, 73, 87, 76, 89, 94, 81, 72
    ],

    "Java": [
        80, 85, 90, 75, 70, 82, 78, 85, 88, 80,
        84, 72, 89, 76, 86, 79, 90, 92, 83, 74
    ],

    "Maths": [
        75, 80, 95, 65, 72, 85, 70, 90, 88, 76,
        81, 69, 93, 74, 87, 78, 91, 89, 82, 73
    ],

    "English": [
        88, 82, 90, 78, 75, 85, 80, 92, 86, 79,
        84, 70, 89, 77, 91, 81, 87, 93, 85, 76
    ],

    "Science": [
        82, 88, 94, 72, 68, 84, 76, 89, 91, 80,
        83, 71, 90, 75, 88, 79, 92, 95, 86, 74
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "English", "Science"]

# Subject Averages

print("Subject Averages:")
print(df[subjects].mean())

# Calculating Total Marks

df["Total"] = df[subjects].sum(axis=1)

# Calculating Grades

def calculate_grade(total):
    percentage = total / 5

    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Total"].apply(calculate_grade)

print("\nStudent Results:")
print(df)

# 1. Grouped Bar Chart

df.set_index("Name")[subjects].head(5).plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Subject Marks of Students")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend(title="Subjects")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 2. Pie Chart

grade_count = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1] + [0] * (len(grade_count) - 1)
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 3. Histogram

plt.figure(figsize=(8, 5))

plt.hist(
    df["Total"],
    bins=6,
    edgecolor="black"
)

plt.title("Distribution of Student Total Marks")
plt.xlabel("Total Marks")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()

# Saving Student Results

df.to_csv("student_results.csv", index=False)

print("\nAll charts and student data saved successfully!")