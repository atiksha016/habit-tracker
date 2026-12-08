import streamlit as st
import matplotlib.pyplot as plt
from tracker import load, streaks, mood_correlation, HABITS

st.title("Habit Tracker: Streaks & Mood Correlation")
st.caption("Demo uses synthetic data. Upload your own CSV with columns: date, exercise, reading, sleep_8h, meditation, mood.")

uploaded = st.file_uploader("Upload your log CSV", type="csv")
df = load(uploaded) if uploaded else load("data/log.csv")

st.subheader("Streaks")
cols = st.columns(len(HABITS))
for col, habit in zip(cols, HABITS):
    current, best = streaks(df[habit])
    col.metric(habit, f"{current} days", f"best {best}")

st.subheader("Habit vs mood")
corr = mood_correlation(df)
st.dataframe(corr)

fig, ax = plt.subplots()
ax.barh(corr["habit"], corr["r"])
ax.set_xlabel("Pearson r with mood")
st.pyplot(fig)

st.subheader("Mood over time (7-day average)")
st.line_chart(df.set_index("date")["mood"].rolling(7).mean())
