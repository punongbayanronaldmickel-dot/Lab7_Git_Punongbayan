import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

# =========================
# REMOVE WARNINGS (OPTIONAL)
# =========================
warnings.filterwarnings("ignore")

# =========================
# LOAD DATASET
# =========================
df = pd.read_csv("SPOTIFY_DATASET/spotify_top_1000_tracks.csv")

student_name = "Ronald Mickel Punongbayan"
student_id = "TUPM-25-0707"

# Extract last 3 digits of ID
id_num = int(student_id[-3:])

# Generate dynamic colors
color1 = f"#{(id_num * 7) % 256:02x}{(id_num * 3) % 256:02x}{(id_num * 5) % 256:02x}"
color2 = f"#{(id_num * 2) % 256:02x}{(id_num * 9) % 256:02x}{(id_num * 4) % 256:02x}"

print("Student:", student_name)
print("Generated Colors:", color1, color2)

# =========================
# PREPROCESSING
# =========================
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
df['year'] = df['release_date'].dt.year
df['decade'] = (df['year'] // 10) * 10

# =========================
# HISTOGRAM
# =========================
df['duration_min'].plot(
    kind='hist',
    bins=30,
    color=color1,
    alpha=0.7
)

plt.title(f"{student_name} ({student_id})\nHistogram of Song Duration")
plt.xlabel('Duration (min)')
plt.ylabel('Frequency')
plt.show()

# =========================
# BOXPLOT
# =========================
sns.boxplot(x='decade', y='popularity', data=df, palette='coolwarm')

plt.title(f"{student_name} ({student_id})\nBoxplot of Popularity by Decade")
plt.xlabel("Decade")
plt.ylabel("Popularity")
plt.show()

# =========================
# COUNT PLOT
# =========================
sns.countplot(
    y='artist',
    data=df,
    order=df['artist'].value_counts().head(10).index,
    palette='viridis'
)

plt.title(f"{student_name} ({student_id})\nTop 10 Artists by Song Count")
plt.xlabel("Number of Songs")
plt.ylabel("Artist")
plt.show()

# =========================
# VIOLIN PLOT
# =========================
sns.violinplot(
    data=df,
    x='duration_min',
    y='decade',
    palette='coolwarm',
    scale='width'
)

plt.title(f"{student_name} ({student_id})\nRidge Style Plot by Decade")
plt.xlabel("Duration (min)")
plt.ylabel("Decade")
plt.show()

print("ALL VISUALIZATIONS COMPLETED SUCCESSFULLY!")