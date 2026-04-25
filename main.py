# main.py
# Runs the full pipeline: Trends → Article → Post
# Run this daily via cron job or manually

import sys
import os
from scripts.fetch_trends import fetch_trending_topics
from scripts.generate_article import generate_arabic_article
from scripts.post_article import post_to_blogger, save_article_locally
# Set to True while testing — saves articles locally instead of posting to WordPress
TEST_MODE = False


def run_pipeline():
    print("=" * 50)
    print("Arabic Trends Blog — Starting Pipeline")
    print("=" * 50)

    # Step 1: Fetch trending topics
    print("\n[Step 1] Fetching trending topics...")
    topics = fetch_trending_topics()

    if not topics:
        print("No topics found. Exiting.")
        return

    print(f"\nFound {len(topics)} topic(s) to process.")

    # Step 2 + 3: Generate and post article for each topic
    for i, item in enumerate(topics, 1):
        print(f"\n--- Topic {i}/{len(topics)}: {item['topic']} ({item['country']}) ---")

        # Generate Arabic article
        print("\n[Step 2] Generating Arabic article...")
        article = generate_arabic_article(
            topic=item["topic"],
            country=item["country"],
            country_arabic=item["country_arabic"]
        )

        # Post or save
        print("\n[Step 3] Publishing...")
        if TEST_MODE:
            print("  (TEST MODE — saving locally, not posting to Blogger)")
            save_article_locally(article)
        else:
            post_to_blogger(article)
    print("\n" + "=" * 50)
    print("Pipeline complete.")
    print("=" * 50)


if __name__ == "__main__":
    run_pipeline()