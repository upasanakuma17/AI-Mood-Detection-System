import customtkinter as ctk
from tkinter import filedialog
import speech_recognition as sr
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Download VADER dictionary
nltk.download("vader_lexicon")

# Theme Settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Sentiment Analyzer
analyzer = SentimentIntensityAnalyzer()

# Main Window
app = ctk.CTk()
app.title("AI Mood Detection System")
app.geometry("900x700")

# ---------------- TITLE ---------------- #

title = ctk.CTkLabel(
    app,
    text="🎙️ AI Mood Detection System",
    font=("Arial", 30, "bold")
)

title.pack(pady=20)

# ---------------- MAIN FRAME ---------------- #

main_frame = ctk.CTkFrame(app)
main_frame.pack(fill="both", expand=True, padx=20, pady=10)

# ---------------- TEXT BOX ---------------- #

text_heading = ctk.CTkLabel(
    main_frame,
    text="Recognized Speech",
    font=("Arial", 18, "bold")
)

text_heading.pack(pady=(20, 5))

text_box = ctk.CTkTextbox(
    main_frame,
    width=750,
    height=180,
    font=("Arial", 14)
)

text_box.pack(padx=20, pady=10)

# ---------------- MOOD ---------------- #

mood_label = ctk.CTkLabel(
    main_frame,
    text="Mood: Waiting...",
    font=("Arial", 24, "bold")
)

mood_label.pack(pady=15)

# ---------------- SCORES ---------------- #

positive_label = ctk.CTkLabel(
    main_frame,
    text="Positive : 0.00"
)

positive_label.pack()

positive_bar = ctk.CTkProgressBar(main_frame)
positive_bar.pack(fill="x", padx=40, pady=5)
positive_bar.set(0)

negative_label = ctk.CTkLabel(
    main_frame,
    text="Negative : 0.00"
)

negative_label.pack()

negative_bar = ctk.CTkProgressBar(main_frame)
negative_bar.pack(fill="x", padx=40, pady=5)
negative_bar.set(0)

neutral_label = ctk.CTkLabel(
    main_frame,
    text="Neutral : 0.00"
)

neutral_label.pack()

neutral_bar = ctk.CTkProgressBar(main_frame)
neutral_bar.pack(fill="x", padx=40, pady=5)
neutral_bar.set(0)

# ---------------- FUNCTION ---------------- #

def analyze_audio():

    file_path = filedialog.askopenfilename(
        title="Select WAV File",
        filetypes=[("WAV Files", "*.wav")]
    )

    if not file_path:
        return

    recognizer = sr.Recognizer()

    try:

        with sr.AudioFile(file_path) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)

        scores = analyzer.polarity_scores(text)

        compound = scores["compound"]

        if compound >= 0.05:
            mood = "😊 Positive"
            color = "lightgreen"

        elif compound <= -0.05:
            mood = "😔 Negative"
            color = "tomato"

        else:
            mood = "😐 Neutral"
            color = "lightblue"

        # Update Text
        text_box.delete("1.0", "end")
        text_box.insert("end", text)

        # Update Mood
        mood_label.configure(
            text=f"Mood: {mood}",
            text_color=color
        )

        # Update Scores
        positive_label.configure(
            text=f"Positive : {scores['pos']:.2f}"
        )

        negative_label.configure(
            text=f"Negative : {scores['neg']:.2f}"
        )

        neutral_label.configure(
            text=f"Neutral : {scores['neu']:.2f}"
        )

        # Update Progress Bars
        positive_bar.set(scores["pos"])
        negative_bar.set(scores["neg"])
        neutral_bar.set(scores["neu"])

    except Exception as e:

        mood_label.configure(
            text=f"Error: {e}",
            text_color="red"
        )

# ---------------- BUTTON ---------------- #

upload_btn = ctk.CTkButton(
    app,
    text="📁 Select Audio File",
    command=analyze_audio,
    width=250,
    height=45,
    font=("Arial", 16, "bold")
)

upload_btn.pack(pady=15)

# ---------------- FOOTER ---------------- #

footer = ctk.CTkLabel(
    app,
    text="AI Mood Detection Project | Python + NLP + Speech Recognition",
    font=("Arial", 12)
)

footer.pack(pady=10)

app.mainloop()