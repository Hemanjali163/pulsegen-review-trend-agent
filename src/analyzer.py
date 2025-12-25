# src/analyzer.py

import os
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROCESSED_FILE = os.path.join(BASE_DIR, "data", "processed", "processed_reviews.csv")

# -----------------------------
# Load data
# -----------------------------
def load_processed_data():
    return pd.read_csv(PROCESSED_FILE)

# -----------------------------
# Embeddings
# -----------------------------
def generate_embeddings(texts):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(texts, show_progress_bar=True)
    return embeddings

# -----------------------------
# Clustering
# -----------------------------
def cluster_reviews(embeddings, n_clusters=5):
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    return kmeans.fit_predict(embeddings)

# -----------------------------
# Topic labeling (DEFINE BEFORE USE)
# -----------------------------
def label_topics(df, top_n=5):
    print("\n🧠 Interpreting topics...\n")

    for topic in sorted(df["topic_id"].unique()):
        print(f"\n🔹 Topic {topic} — Sample reviews:")

        samples = (
            df[df["topic_id"] == topic]["clean_review"]
            .dropna()
            .sample(min(top_n, len(df[df["topic_id"] == topic])))
            .tolist()
        )

        for i, text in enumerate(samples, 1):
            print(f"{i}. {text[:200]}...")

# -----------------------------
# Main analysis pipeline
# -----------------------------
def analyze_reviews():
    print("🔹 Loading processed reviews...")
    df = load_processed_data()

    print("🔹 Cleaning text column for embeddings...")
    df = df.dropna(subset=["clean_review"])
    df["clean_review"] = df["clean_review"].astype(str)
    df = df[df["clean_review"].str.strip().astype(bool)]

    texts = df["clean_review"].tolist()

    print("🔹 Generating embeddings...")
    embeddings = generate_embeddings(texts)

    print("🔹 Clustering reviews...")
    labels = cluster_reviews(embeddings)

    df["topic_id"] = labels

    topic_summary = (
        df.groupby("topic_id")
        .size()
        .reset_index(name="count")
        .sort_values("count", ascending=False)
    )

    print("\n📊 Top detected topics (by frequency):")
    print(topic_summary.head(10))

    return df, topic_summary

# -----------------------------
# Script entry point
# -----------------------------
if __name__ == "__main__":
    df, summary = analyze_reviews()
    label_topics(df)
