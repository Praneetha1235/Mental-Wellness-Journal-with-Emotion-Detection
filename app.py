
import streamlit as st
import pandas as pd
from datetime import datetime
from emotion_utils import detect_emotion
from mood_chart import generate_mood_chart
from suggestions import get_positive_suggestions

st.set_page_config(page_title="Therapy Journal", layout="centered")
st.title("📝 Therapy Journal with Emotion Detection")
st.markdown("Write your thoughts. The app detects your emotion and tracks your mood over time.")

# Load journal
try:
    journal_df = pd.read_csv("journal.csv")
except FileNotFoundError:
    journal_df = pd.DataFrame(columns=["Date", "Entry", "Emotion"])

# Input
entry = st.text_area("Write your journal entry here:", height=200)

if st.button("Analyze & Save"):
    if entry.strip() == "":
        st.warning("Please write something.")
    else:
        emotion = detect_emotion(entry)
        new_row = {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Entry": entry,
            "Emotion": emotion
        }
        journal_df = pd.concat([journal_df, pd.DataFrame([new_row])], ignore_index=True)
        journal_df.to_csv("journal.csv", index=False)
        st.success(f"Saved! Detected Emotion: **{emotion}**")

        # Show suggestions if mood is negative
        tips = get_positive_suggestions(emotion)
        if tips:
            st.subheader("💡 Some Positive Suggestions for You")
            for tip in tips:
                st.markdown(f"✅ {tip}")

# Display entries
if not journal_df.empty:
    st.subheader("📔 Past Journal Entries")
    st.dataframe(journal_df[["Date", "Emotion"]].sort_values(by="Date", ascending=False), use_container_width=True)

    st.subheader("📈 Mood Chart")
    fig = generate_mood_chart()
    if fig:
        st.pyplot(fig)
    else:
        st.info("Not enough entries to generate chart.")
