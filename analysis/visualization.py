import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ----------------------------------------------------
# SETUP ABSOLUTE PATHS
# ----------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # /analysis
PROJECT_DIR = os.path.dirname(BASE_DIR)

data_path = os.path.join(PROJECT_DIR, "data", "processed", "spotify_house_music.csv")
output_dir = os.path.join(PROJECT_DIR, "outputs")

os.makedirs(output_dir, exist_ok=True)

# Load dataset
df = pd.read_csv(data_path)
sns.set_style("whitegrid")

# ----------------------------------------------------
# 1. TEMPO DISTRIBUTION
# ----------------------------------------------------
plt.figure(figsize=(10, 5))
sns.histplot(df['tempo'], kde=True, bins=30)
plt.title("Tempo Distribution of House Tracks")
plt.xlabel("Tempo (BPM)")
plt.savefig(os.path.join(output_dir, "tempo_distribution.png"))
plt.close()

# ----------------------------------------------------
# 2. DANCEABILITY VS ENERGY
# ----------------------------------------------------
plt.figure(figsize=(8, 6))
sns.scatterplot(x='danceability', y='energy', data=df)
plt.title("Danceability vs Energy in House Tracks")
plt.savefig(os.path.join(output_dir, "danceability_vs_energy.png"))
plt.close()

# ----------------------------------------------------
# 3. POPULARITY DISTRIBUTION
# ----------------------------------------------------
plt.figure(figsize=(10, 5))
sns.histplot(df['popularity'], kde=True, bins=30)
plt.title("Popularity Distribution of House Tracks")
plt.savefig(os.path.join(output_dir, "popularity_distribution.png"))
plt.close()

# ----------------------------------------------------
# 4. TOP HOUSE ARTISTS
# ----------------------------------------------------
plt.figure(figsize=(10, 6))
df['artists'].value_counts().head(20).plot(kind='bar')
plt.title("Top 20 House Artists")
plt.ylabel("Number of Tracks")
plt.savefig(os.path.join(output_dir, "top_house_artists.png"))
plt.close()

# ----------------------------------------------------
# 5. CORRELATION HEATMAP
# ----------------------------------------------------
plt.figure(figsize=(12, 8))
numeric_cols = ['danceability', 'energy', 'valence', 'tempo', 'popularity']
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap: House Music Features")
plt.savefig(os.path.join(output_dir, "correlation_heatmap.png"))
plt.close()

print("✔ Visualizations saved into outputs/ folder!")

