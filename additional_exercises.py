import pandas as pd

df = pd.read_csv("SPOTIFY_DATASET/spotify_top_1000_tracks.csv")

print("File loaded successfully!")
print(df.head())

# ✔ ADD THIS (COLUMN CHECK)
print("\nDATASET COLUMNS:")
print(df.columns)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# LOAD DATASET
# =========================
df = pd.read_csv("SPOTIFY_DATASET/spotify_top_1000_tracks.csv")

print("File loaded successfully!")
print(df.head())

print("\nDATASET COLUMNS:")
print(df.columns)

# =========================
# DATA PREPARATION
# =========================
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
df['year'] = df['release_date'].dt.year

# =========================
# STUDENT INFO (optional for title use)
# =========================
student_name = "Ronald Mickel Punongbayan"
student_id = "202512345"

# =========================
# EXERCISE 1: LONGEST TRACKS
# =========================
top10 = df.nlargest(10, 'duration_min')

print("\nTOP 10 LONGEST TRACKS")
print(top10[['track_name', 'artist', 'duration_min']])

plt.figure(figsize=(10,6))
sns.barplot(data=top10, y='track_name', x='duration_min', color='steelblue')

plt.title(f"{student_name} ({student_id}) - Top 10 Longest Tracks")
plt.xlabel("Duration (min)")
plt.ylabel("Track Name")
plt.tight_layout()
plt.show()

# =========================
# EXERCISE 2: RELEASE TREND
# =========================
yearly = df['year'].value_counts().sort_index()
cumulative = yearly.cumsum()

plt.figure(figsize=(12,6))

plt.bar(yearly.index, yearly.values, color='skyblue', label="Yearly Releases")
plt.plot(cumulative.index, cumulative.values, color='red', marker='o', label="Cumulative Growth")

plt.title(f"{student_name} ({student_id}) - Song Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Songs")
plt.legend()
plt.grid(True)
plt.show()

# =========================
# EXERCISE 3: DENSITY MAP (SAFE VERSION)
# =========================
years = sorted(df['year'].dropna().unique())[:15]

for y in years:
    subset = df[df['year'] == y]

    plt.figure(figsize=(6,4))

    plt.hexbin(
        subset['duration_min'],
        subset['popularity'],
        gridsize=20,
        cmap='coolwarm'
    )

    plt.title(f"{student_name} ({student_id}) - Year {int(y)}")
    plt.xlabel("Duration (min)")
    plt.ylabel("Popularity")

    plt.show()