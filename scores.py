import requests
import matplotlib.pyplot as plt

response = requests.get("http://localhost:5000/students", timeout=10)
response.raise_for_status()
data = response.json()

names = [s["name"] for s in data]
scores = [s["score"] for s in data]

print("Average:", sum(scores) / len(scores))
plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.savefig("student_scores.png")
plt.show()
