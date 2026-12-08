import pandas as pd
from scipy.stats import pearsonr

HABITS = ["exercise", "reading", "sleep_8h", "meditation"]


def load(path):
    """Load a habit log CSV and sort it by date."""
    return pd.read_csv(path, parse_dates=["date"]).sort_values("date")


def streaks(series):
    """Return (current streak, longest streak) for a 0/1 habit series."""
    current = longest = 0
    for value in series:
        current = current + 1 if value == 1 else 0
        longest = max(longest, current)
    return current, longest


def mood_correlation(df):
    """Pearson correlation between each habit and mood, plus average mood on done vs skipped days."""
    rows = []
    for habit in HABITS:
        r, p = pearsonr(df[habit], df["mood"])
        rows.append({
            "habit": habit,
            "r": round(r, 2),
            "p_value": round(p, 4),
            "mood_done": round(df.loc[df[habit] == 1, "mood"].mean(), 2),
            "mood_skipped": round(df.loc[df[habit] == 0, "mood"].mean(), 2),
        })
    return pd.DataFrame(rows).sort_values("r", ascending=False)
