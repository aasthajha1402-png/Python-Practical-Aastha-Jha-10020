# Name: Aastha Jha
# Roll Number: 10020
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime

# Creating sample log file

logs = [
    "INFO Server started successfully",
    "ERROR Database connection failed",
    "WARNING Low memory available",
    "INFO User logged in",
    "ERROR File not found",
    "INFO Server running",
    "WARNING Disk space low",
    "INFO User logged out",
    "ERROR Connection timeout",
    "INFO Request received",
    "INFO Request completed",
    "ERROR Database error",
    "WARNING High CPU usage",
    "INFO Backup started",
    "INFO Backup completed",
    "ERROR Access denied",
    "INFO New user registered",
    "WARNING Slow response",
    "ERROR Server error",
    "INFO System running",
    "INFO Application started",
    "ERROR Network failure"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

# Reading log file

with open("server.log", "r") as file:
    content = file.readlines()

line_count = len(content)
word_count = 0
char_count = 0

severity_count = Counter()
word_frequency = Counter()

for line in content:
    words = line.split()

    word_count += len(words)
    char_count += len(line)

    for word in words:
        word_frequency[word.lower()] += 1

    for severity in ["INFO", "ERROR", "WARNING"]:
        if severity in line:
            severity_count[severity] += 1

# Generating report

report = f"""
LOG FILE ANALYSIS REPORT

Total Lines: {line_count}
Total Words: {word_count}
Total Characters: {char_count}

Severity Count:
{dict(severity_count)}

Top 5 Frequent Words:
{word_frequency.most_common(5)}
"""

print(report)

with open("report.txt", "w") as file:
    file.write(report)

# Creating audit file

with open("audit.txt", "a") as file:
    file.write("Report generated at: ")
    file.write(str(datetime.now()) + "\n")

print("server.log created successfully.")
print("report.txt created successfully.")
print("audit.txt updated successfully.")