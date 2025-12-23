import feedparser
import pandas as pd
from datetime import datetime, timezone
from pathlib import Path

RSS_FEEDS = [
    "http://feeds.bbci.co.uk/news/world/rss.xml",
    "https://www.aljazeera.com/xml/rss/all.xml",
    "https://feeds.reuters.com/Reuters/worldNews" ,
    "https://feeds.reuters.com/reuters/topNews" ,
    "https://rss.nytimes.com/services/xml/rss/nyt/World.xml" ,
    "https://www.theguardian.com/world/rss" ,
]

def parse_entry(entry, source_url: str) -> dict:
    published = None
    if "published_parsed" in entry and entry.published_parsed:
        published = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
    return {
        "title": entry.get("title", ""),
        "link": entry.get("link", ""),
        "published_utc": published.isoformat() if published else None,
        "source_feed": source_url,
    }

def main():
    rows = []
    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)
        for entry in feed.entries:
            rows.append(parse_entry(entry, feed_url))

    df = pd.DataFrame(rows).drop_duplicates(subset=["title", "link"])

    out_dir = Path("data/raw")
    out_dir.mkdir(parents=True, exist_ok=True)

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M")
    out_path = out_dir / f"headlines_{stamp}.csv"
    df.to_csv(out_path, index=False)
    print(f"Saved {len(df)} headlines to {out_path}")

if __name__ == "__main__":
    main()