import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_csv("results.csv")

# Get latest entry
latest = data.iloc[-1]

# Scores
scores = [
    latest["Positive"],
    latest["Negative"],
    latest["Neutral"]
]

labels = [
    "Positive",
    "Negative",
    "Neutral"
]

# Bar Chart
plt.figure(figsize=(6, 4))

plt.bar(labels, scores)

plt.title("Sentiment Analysis Result")
plt.ylabel("Score")

plt.show()

plt.figure(figsize=(6, 6))

plt.pie(
    scores,
    labels=labels,
    autopct='%1.1f%%'
)

plt.title("Mood Distribution")

plt.show()