
import pandas as pd
import matplotlib.pyplot as plt

def generate_mood_chart():
    try:
        df = pd.read_csv("journal.csv")
        df["Date"] = pd.to_datetime(df["Date"])
        mood_scale = {
            "Very Negative": 1,
            "Negative": 2,
            "Neutral": 3,
            "Positive": 4,
            "Very Positive": 5
        }
        df["Mood"] = df["Emotion"].map(mood_scale)
        df = df.sort_values("Date")

        if len(df) < 2:
            return None

        fig, ax = plt.subplots()
        ax.plot(df["Date"], df["Mood"], marker='o', linestyle='-')
        ax.set_yticks(list(mood_scale.values()))
        ax.set_yticklabels(list(mood_scale.keys()))
        ax.set_title("Mood Over Time")
        ax.set_xlabel("Date")
        ax.set_ylabel("Mood")
        plt.xticks(rotation=30)
        plt.tight_layout()
        return fig
    except:
        return None
