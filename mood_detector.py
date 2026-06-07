import speech_recognition as sr
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import csv
import os


# Download VADER dictionary (first time only)
nltk.download('vader_lexicon')

recognizer = sr.Recognizer()

try:
    # Read audio file
    with sr.AudioFile("sample.wav") as source:
        print("Reading audio...")
        audio = recognizer.record(source)

    # Convert speech to text
    text = recognizer.recognize_google(audio)

    print("\nRecognized Text:")
    print(text)

    # Sentiment Analysis
    analyzer = SentimentIntensityAnalyzer()
    scores = analyzer.polarity_scores(text)

    print("\nDetailed Analysis")
    print("-" * 30)

    print(f"Positive Score : {scores['pos']:.2f}")
    print(f"Negative Score : {scores['neg']:.2f}")
    print(f"Neutral Score  : {scores['neu']:.2f}")
    print(f"Compound Score : {scores['compound']:.2f}")

    # Mood Detection
    if scores['compound'] >= 0.05:
        mood = "Positive 😊"
    elif scores['compound'] <= -0.05:
        mood = "Negative 😔"
    else:
        mood = "Neutral 😐"

    print(f"\nDetected Mood: {mood}")

    # Save results to CSV
    file_exists = os.path.isfile("results.csv")

    with open("results.csv", "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Text",
                "Positive",
                "Negative",
                "Neutral",
                "Compound",
                "Mood"
            ])

        writer.writerow([
            text,
            scores['pos'],
            scores['neg'],
            scores['neu'],
            scores['compound'],
            mood
        ])

    print("\nResult saved to results.csv")

except Exception as e:
    print("Error:", e)