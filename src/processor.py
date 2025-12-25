# src/processor.py

"""
Cleans raw Google Play reviews and saves processed data
"""

import pandas as pd
import os
import re


def clean_text(text):
    if pd.isna(text):
        return ""

    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def process_latest_raw_file():
    # Resolve project root safely
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_dir = os.path.join(BASE_DIR, "data", "raw")
    processed_dir = os.path.join(BASE_DIR, "data", "processed")

    # Ensure processed directory exists safely (Windows-friendly)
    if not os.path.isdir(processed_dir):
        if os.path.exists(processed_dir):
            os.remove(processed_dir)
        os.makedirs(processed_dir)

    raw_files = sorted(
        [f for f in os.listdir(raw_dir) if f.endswith(".csv")],
        reverse=True
    )

    if not raw_files:
        raise FileNotFoundError("No raw CSV files found in data/raw")

    latest_file = raw_files[0]
    raw_path = os.path.join(raw_dir, latest_file)

    print(f"🔹 Processing file: {latest_file}")

    df = pd.read_csv(raw_path)

    df["clean_review"] = df["review"].apply(clean_text)

    output_path = os.path.join(processed_dir, "processed_reviews.csv")
    df.to_csv(output_path, index=False)

    print(f"✅ Cleaned data saved to {output_path}")

    return output_path


if __name__ == "__main__":
    process_latest_raw_file()
