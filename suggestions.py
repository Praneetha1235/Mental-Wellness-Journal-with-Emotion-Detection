
import random

def get_positive_suggestions(emotion, count=2):
    suggestions = {
        "Negative": [
            "Try taking a short walk to clear your mind.",
            "Practice deep breathing for 5 minutes.",
            "Write down 3 things you're grateful for.",
            "Listen to your favorite uplifting music."
        ],
        "Very Negative": [
            "Reach out to a trusted friend or family member.",
            "Consider writing about a positive memory.",
            "Try a short guided meditation on YouTube.",
            "Remind yourself: This too shall pass."
        ]
    }
    tips = suggestions.get(emotion, [])
    return random.sample(tips, min(len(tips), count))
