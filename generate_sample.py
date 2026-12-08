import os
import numpy as np
import pandas as pd

os.makedirs("data", exist_ok=True)
rng = np.random.default_rng(42)

days = pd.date_range("2026-09-01", periods=90)
df = pd.DataFrame({"date": days})

for habit, p in [("exercise", 0.6), ("reading", 0.5), ("sleep_8h", 0.55), ("meditation", 0.4)]:
    df[habit] = rng.binomial(1, p, 90)

df["mood"] = (
    5
    + 1.5 * df["exercise"]
    + 1.0 * df["sleep_8h"]
    + 0.5 * df["meditation"]
    + rng.normal(0, 1, 90)
).clip(1, 10).round(1)

df.to_csv("data/log.csv", index=False)
print("Saved data/log.csv with", len(df), "rows")
