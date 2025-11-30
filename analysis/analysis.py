import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ----------------------------------------------------
# SETUP ABSOLUTE PATHS
# ----------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # /analysis
PROJECT_DIR = os.path.dirname(BASE_DIR)                # Spotify-House-Project

raw_dir = os.path.join(PROJECT_DIR, "data", "raw")
processed_dir = os.path.join(PROJECT_DIR, "data", "processed")
output_dir = os.path.join(PROJECT_DIR, "outputs")

os.makedirs(processed_dir, exist_ok=True)
os.makedirs(output_dir, exist_ok=True)

# Correct filenames
tracks_path = os.path.join(raw_dir, "spotify-tracks.csv")
charts_path = os.path.join(raw_dir, "spotify_data clean.csv")

print("Loading files from:")
print("Tracks: ", tracks_path)
print("Charts:", charts_path)

# ----------------------------------------------------
# LOAD DATASETS
# ----------------------------------------------------
tracks = pd.read_csv(tracks_path)
charts = pd.read_csv(charts_path)

# Print info
print("\n=== Tracks Dataset ===")
print(tracks.head())
print("\nColumns in tracks:")
print(list(tracks.columns))

print("\n=== Charts Dataset ===")
print(charts.head())
print("\nColumns in charts:")
print(list(charts.columns))

# ----------------------------------------------------
# FILTER FOR HOUSE GENRES
# ----------------------------------------------------
tracks['track_genre_lower'] = tracks['track_genre'].str.lower()

house_genres = ['house', 'deep house', 'tech house', 'progressive house', 'electro house']
house_tracks = tracks[tracks['track_genre_lower'].isin(house_genres)]

print("\n=== Number of House Tracks Found ===")
print(len(house_tracks))

# ----------------------------------------------------
# MERGE DATASETS
# ----------------------------------------------------
merged = pd.merge(house_tracks, charts, on='track_id', how='left')

print("\n=== Merged Dataset Preview ===")
print(merged.head())
print("\nMerged dataset has", len(merged), "rows.")

# Save merged dataset
merged.to_csv(os.path.join(processed_dir, "spotify_house_music.csv"), index=False)

print("\n✔ Saved merged house dataset to:", os.path.join(processed_dir, "spotify_house_music.csv"))

