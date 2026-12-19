# Name: Aastha Jha
# Roll Number: 10020
# Unit: 4
# Question Number: 4.2

import csv
import json
import xml.etree.ElementTree as ET
import html

# Creating CSV file

data = [
    ["Name", "Department", "Salary"],
    ["Aastha", "IT", 30000],
    ["Rahul", "HR", 25000],
    ["Srishti", "IT", 35000],
    ["Aman", "Sales", 28000],
    ["Priya", "HR", 32000],
    ["Rohit", "IT", 40000],
    ["Neha", "Sales", 27000],
    ["Karan", "IT", 38000],
    ["Pooja", "HR", 29000],
    ["Arjun", "Sales", 31000],
    ["Simran", "IT", 36000]
]

with open("employees.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Reading CSV file

with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

# Calculating department summary

summary = {}

for emp in employees:
    dept = emp["Department"]
    salary = int(emp["Salary"])

    if dept not in summary:
        summary[dept] = []

    summary[dept].append(salary)

print("Department Summary:")

for dept, salaries in summary.items():
    print("\nDepartment:", dept)
    print("Count:", len(salaries))
    print("Minimum Salary:", min(salaries))
    print("Maximum Salary:", max(salaries))
    print("Average Salary:", sum(salaries) / len(salaries))

# Filtering employees

filtered = [
    emp for emp in employees
    if int(emp["Salary"]) > 30000
]

print("\nEmployees with salary above 30000:")

for emp in filtered:
    print(emp)

# CSV to JSON

with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)

# CSV to XML

root = ET.Element("Employees")

for emp in employees:
    employee = ET.SubElement(root, "Employee")

    for key, value in emp.items():
        element = ET.SubElement(employee, key)
        element.text = str(value)

tree = ET.ElementTree(root)
tree.write("employees.xml", encoding="utf-8",
           xml_declaration=True)

# CSV to HTML

html_content = """
<html>
<head>
<title>Employee Data</title>
</head>
<body>
<h2>Employee Details</h2>
<table border="1">
<tr><th>Name</th><th>Department</th><th>Salary</th></tr>
"""

for emp in employees:
    html_content += "<tr>"
    for value in emp.values():
        html_content += "<td>" + html.escape(str(value)) + "</td>"
    html_content += "</tr>"

html_content += """
</table>
</body>
</html>
"""

with open("employees.html", "w") as file:
    file.write(html_content)

print("\nAll files created successfully!")
print("employees.csv")
print("employees.json")
print("employees.xml")
print("employees.html")