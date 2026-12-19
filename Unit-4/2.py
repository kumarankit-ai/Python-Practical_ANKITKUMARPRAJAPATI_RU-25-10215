# Ankit Kumar Prajapati
# ERP - RU-25-10215

import csv
import json
import xml.etree.ElementTree as ET
import html

# Create sample CSV file
students = [
    ["ID", "Name", "Branch", "Marks"],
    [1, "Aryan", "AIML", 85],
    [2, "Rahul", "CSE", 72],
    [3, "Priya", "AIML", 91],
    [4, "Aman", "IT", 45],
    [5, "Neha", "CSE", 65]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# Read CSV file
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)

print("--- Student Records ---")
for student in data:
    print(student)

# Calculate statistics
marks = [int(student["Marks"]) for student in data]

print("\nTotal Students:", len(data))
print("Average Marks:", sum(marks) / len(marks))
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

# Filter students with marks >= 50
passed_students = [
    student for student in data
    if int(student["Marks"]) >= 50
]

print("\nPassed Students:")
for student in passed_students:
    print(student["Name"])

# Convert to JSON
with open("students.json", "w") as file:
    json.dump(data, file, indent=4)

# Convert to XML
root = ET.Element("Students")

for student in data:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = value

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Convert to HTML
with open("students.html", "w") as file:
    file.write("<html><body>")
    file.write("<h2>Student Records</h2>")
    file.write("<table border='1'>")

    file.write("<tr>")
    for heading in data[0].keys():
        file.write(f"<th>{html.escape(heading)}</th>")
    file.write("</tr>")

    for student in data:
        file.write("<tr>")
        for value in student.values():
            file.write(f"<td>{html.escape(value)}</td>")
        file.write("</tr>")

    file.write("</table></body></html>")

print("\nFiles Created Successfully:")
print("students.json")
print("students.xml")
print("students.html")