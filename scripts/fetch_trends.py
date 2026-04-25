# scripts/fetch_trends.py
import requests
import xml.etree.ElementTree as ET
import sys
sys.path.insert(0, '/home/jaw/arabic-trends-blog')
from config.settings import TOPICS_PER_COUNTRY

def fetch_trending_topics():
    results = []

    countries = [
        ("Morocco",      "المغرب",   "MA"),
        ("Egypt",        "مصر",      "EG"),
        ("Saudi Arabia", "السعودية", "SA"),
        ("Algeria",      "الجزائر",  "DZ"),
    ]

    for country_name, country_arabic, geo_code in countries:
        print(f"Fetching trends for {country_name}...")
        try:
            url = f"https://trends.google.com/trending/rss?geo={geo_code}"
            response = requests.get(url, timeout=10)

            if response.status_code == 200:
                root = ET.fromstring(response.content)
                items = root.findall('./channel/item/title')
                topics = [item.text for item in items[:TOPICS_PER_COUNTRY]]

                for topic in topics:
                    results.append({
                        "country": country_name,
                        "country_arabic": country_arabic,
                        "geo": geo_code,
                        "topic": topic
                    })
                    print(f"  → Found topic: {topic}")
            else:
                print(f"  → Failed: status {response.status_code}")

        except Exception as e:
            print(f"  → Error fetching {country_name}: {e}")

    return results

if __name__ == "__main__":
    topics = fetch_trending_topics()
    print("\n--- Results ---")
    for item in topics:
        print(f"{item['country']}: {item['topic']}")