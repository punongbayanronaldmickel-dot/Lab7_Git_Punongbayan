import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# LOAD DATASET (SAFE FIX)
# =========================
dataset_path = os.path.join("SPOTIFY_DATASET", "spotify_top_1000_tracks.csv")

if not os.path.exists(dataset_path):
    print("❌ CSV NOT FOUND. Check SPOTIFY_DATASET folder and filename.")
    exit()

df = pd.read_csv(dataset_path)

# =========================
# STUDENT INFO
# =========================
student_name = "Ronald Mickel Punongbayani"
student_id = "202512345"

id_num = int(student_id[-3:])
color1 = f"#{(id_num * 7) % 256:02x}{(id_num * 3) % 256:02x}{(id_num * 5) % 256:02x}"
color2 = f"#{(id_num * 2) % 256:02x}{(id_num * 9) % 256:02x}{(id_num * 4) % 256:02x}"

# =========================
# DATA PREPARATION (SAFE)
# =========================
df['release_year'] = pd.to_datetime(df['release_date'], errors='coerce').dt.year
df['decade'] = (df['release_year'] // 10) * 10

df = df.dropna(subset=['decade', 'release_year'])

# =========================
# 1. HISTOGRAM
# =========================
df['duration_min'].plot(kind='hist', bins=30, color=color1, alpha=0.7)
plt.title("Histogram of Song Duration")
plt.show()

# =========================
# 2. BOX PLOT
# =========================
sns.boxplot(x='decade', y='popularity', data=df)
plt.title("Popularity by Decade")
plt.show()

# =========================
# 3. TOP ARTISTS
# =========================
sns.countplot(
    y='artist',
    data=df,
    order=df['artist'].value_counts().head(10).index
)
plt.title("Top 10 Artists")
plt.show()

# =========================
# 4. VIOLIN PLOT
# =========================
sns.violinplot(x='decade', y='duration_min', data=df)
plt.title("Duration by Decade")
plt.show()

# =========================
# 5. LINE GRAPH
# =========================
avg_pop = df.groupby('decade')['popularity'].mean()
avg_pop.plot(marker='o', color=color1)
plt.title("Average Popularity per Decade")
plt.show()

# =========================
# 6. AREA PLOT
# =========================
df['release_year'].value_counts().sort_index().plot(kind='area', color=color2, alpha=0.7)
plt.title("Songs Over Time")
plt.show()

# =========================
# 7. FACET GRID
# =========================
g = sns.FacetGrid(df, col='decade', col_wrap=4)
g.map_dataframe(sns.scatterplot, x='duration_min', y='popularity')
plt.show()

# =========================
# 8. LONGEST SONGS
# =========================
longest = df.nlargest(10, 'duration_min')
plt.stem(longest['track_name'], longest['duration_min'])
plt.xticks(rotation=90)
plt.show()

# =========================
# 9. AVG DURATION
# =========================
avg_duration = df.groupby('artist')['duration_min'].mean().nlargest(5)
plt.plot(avg_duration.values, avg_duration.index, 'o')
plt.show()

# =========================
# 10. STACKED BAR
# =========================
crosstab = pd.crosstab(df['decade'], df['artist'])
top3 = df['artist'].value_counts().head(3).index
crosstab[top3].plot(kind='bar', stacked=True)
plt.show()

# =========================
# 11. TOP TRACKS
# =========================
top_tracks = df.nlargest(10, 'popularity')
plt.barh(top_tracks['track_name'], top_tracks['popularity'])
plt.gca().invert_yaxis()
plt.show()

# =========================
# 12. STRIP PLOT
# =========================
top_artists = df['artist'].value_counts().head(3).index
sns.stripplot(data=df[df['artist'].isin(top_artists)],
              x='artist', y='duration_min')
plt.show()

# =========================
# 13. PIE CHART
# =========================
top_albums = df['album'].value_counts().head(5)
plt.pie(top_albums, labels=top_albums.index, autopct='%1.1f%%')
plt.show()

# =========================
# 14. CLUSTER MAP (SAFE FIX)
# =========================
try:
    sns.clustermap(df[['popularity','duration_min']].corr(), annot=True)
    plt.show()
except:
    print("⚠ Skipping clustermap (scipy not installed)")

# =========================
# 15. PAIRPLOT
# =========================
sns.pairplot(df[['duration_min','popularity','release_year']])
plt.show()

# =========================
# 16. BAR PER YEAR
# =========================
df['release_year'].value_counts().sort_index().plot(kind='bar')
plt.show()

# =========================
# 17. SWARM PLOT
# =========================
sns.swarmplot(data=df.head(50), x='artist', y='popularity')
plt.xticks(rotation=45)
plt.show()

# =========================
# 18. HEXBIN
# =========================
plt.hexbin(df['duration_min'], df['popularity'], gridsize=20, cmap='coolwarm')
plt.show()

# =========================
# 19. ECDF
# =========================
sns.ecdfplot(data=df, x='duration_min', color=color1)
plt.show()

# =========================
# 20. GROUPED BAR
# =========================
avg_artist_decade = df.groupby(['decade','artist'])['popularity'].mean().unstack()

if len(top3) > 0:
    avg_artist_decade[top3].plot(kind='bar', figsize=(8,4))
    plt.show()