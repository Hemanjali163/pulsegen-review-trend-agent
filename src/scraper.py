# src/scraper.py

"""
Scrapes Google Play Store reviews and saves them to data/raw/
"""

from google_play_scraper import reviews
import pandas as pd
from datetime import datetime
import os


def scrape_reviews(
    app_id: str,
    language: str = "en",
    country: str = "in",
    count: int = 200
):
    print("🔹 Starting review scraping...")

    result, _ = reviews(
        app_id,
        lang=language,
        country=country,
        count=count
    )

    print(f"✅ Collected {len(result)} reviews")

    # Convert to DataFrame
    df = pd.DataFrame(result)

    # Keep required columns
    df = df[["userName", "score", "content", "at"]]

    # Rename columns
    df.rename(
        columns={
            "userName": "user",
            "score": "rating",
            "content": "review",
            "at": "date",
        },
        inplace=True,
    )

    # Resolve project root safely
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    raw_path = os.path.join(BASE_DIR, "data", "raw")

    # Ensure directory exists (safe on Windows)
    os.makedirs(raw_path, exist_ok=True)

    # Save file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(raw_path, f"reviews_{timestamp}.csv")
    df.to_csv(file_path, index=False)

    print(f"📁 Reviews saved to {file_path}")

    return file_path


if __name__ == "__main__":
    scrape_reviews("com.instagram.android")
