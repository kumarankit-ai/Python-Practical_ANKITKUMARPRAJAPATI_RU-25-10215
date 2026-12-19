# Ankit Kumar Prajapati
# ERP - RU-25-10215

import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset
data = {
    "Name": ["Aryan", "Rahul", "Priya", "Aman", "Neha"],
    "Maths": [85, 70, 95, 45, 60],
    "Science": [80, 75, 90, 50, 65],
    "English": [88, 72, 92, 55, 70]
}

df = pd.DataFrame(data)

print("--- Student Performance Data ---")
print(df)

# Calculate total and percentage
df["Total"] = df["Maths"] + df["Science"] + df["English"]
df["Percentage"] = df["Total"] / 3

# Assign grades
def calculate_grade(percentage):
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

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("\n--- Final Student Results ---")
print(df)

# Calculate subject averages
subjects = ["Maths", "Science", "English"]
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Bar Chart: Subject Averages
plt.figure(figsize=(7, 5))
averages.plot(kind="bar")
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("subject_averages.png")
plt.show()

# Pie Chart: Grade Distribution
grade_counts = df["Grade"].value_counts()

plt.figure(figsize=(6, 6))
grade_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Student Grade Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("grade_distribution.png")
plt.show()

# Histogram: Student Percentages
plt.figure(figsize=(7, 5))
plt.hist(df["Percentage"], bins=5, edgecolor="black")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("percentage_histogram.png")
plt.show()

# Display topper
topper = df.loc[df["Percentage"].idxmax()]

print("\nClass Topper:", topper["Name"])
print("Topper Percentage:", topper["Percentage"])

print("\nCharts Saved Successfully!")