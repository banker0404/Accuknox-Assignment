import requests
import pandas as pd
import matplotlib.pyplot as plt
import random

url = "https://dummyjson.com/users"

response  = requests.get(url)
data = response.json()

users = data['users'][:30] #get 30 students details

students = []
scores = []

for user in users:
    name = user["firstName"] + " " + user["lastName"]
    score = random.randint(0, 100) #generates scoers for studens
    students.append(name)
    scores.append(score)

df = pd.DataFrame({'Student': students, 'Score': scores})

avg_score = df["Score"].mean()

print(f"Average Score: {avg_score}")

plt.figure(figsize=(12, 6))
plt.bar(df["Student"], df["Score"])
plt.xlabel('Students')
plt.ylabel('Scores')
plt.title('Student Scores')
plt.xticks(rotation=45)

plt.show()