
import requests
import matplotlib.pyplot as plt

url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

response = requests.get(url, timeout=20)
response.raise_for_status()

data = response.json()

subjects = [
    "math_score",
    "history_score",
    "physics_score",
    "chemistry_score",
    "biology_score",
    "english_score",
    "geography_score"
]

subject_averages = {}

for subject in subjects:
    total = sum(student[subject] for student in data)
    average = total / len(data)
    subject_averages[subject] = average

overall_average = sum(subject_averages.values()) / len(subjects)

print("Total Students:", len(data))
print("\nAverage Score for Each Subject:")

for subject, average in subject_averages.items():
    print(subject, ":", round(average, 2))

print("\nOverall Average Score:", round(overall_average, 2))

subject_names = [
    "Math",
    "History",
    "Physics",
    "Chemistry",
    "Biology",
    "English",
    "Geography"
]

plt.figure(figsize=(10, 6))

plt.bar(subject_names, subject_averages.values())

for i, average in enumerate(subject_averages.values()):
    plt.text(i, average + 0.5, f"{average:.2f}", ha="center")

plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.title("Average Student Scores by Subject")

plt.tight_layout()

plt.savefig("student_scores_chart.png")
plt.show()
