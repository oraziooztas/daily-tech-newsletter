"""Fetch news from RSS feeds."""

import feedparser
from datetime import datetime, timedelta, timezone
from typing import TypedDict


class NewsItem(TypedDict):
    title: str
    description: str
    link: str
    published: str
    source: str


RSS_FEEDS = {
    "CNBC Technology": "https://www.cnbc.com/id/19854910/device/rss/rss.html",
    "CNBC Business": "https://www.cnbc.com/id/10001147/device/rss/rss.html",
}


def parse_date(entry: dict) -> datetime | None:
    """Parse date from feed entry."""
    if hasattr(entry, "published_parsed") and entry.published_parsed:
        return datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
    if hasattr(entry, "updated_parsed") and entry.updated_parsed:
        return datetime(*entry.updated_parsed[:6], tzinfo=timezone.utc)
    return None


def fetch_news(hours: int = 24) -> list[NewsItem]:
    """Fetch news from all RSS feeds from the last N hours."""
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    all_news: list[NewsItem] = []

    for source_name, feed_url in RSS_FEEDS.items():
        try:
            feed = feedparser.parse(feed_url)

            for entry in feed.entries:
                pub_date = parse_date(entry)

                # Skip old entries
                if pub_date and pub_date < cutoff:
                    continue

                news_item: NewsItem = {
                    "title": entry.get("title", "No title"),
                    "description": entry.get("summary", entry.get("description", "")),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", ""),
                    "source": source_name,
                }
                all_news.append(news_item)

        except Exception as e:
            print(f"Error fetching {source_name}: {e}")

    # Sort by date (newest first)
    all_news.sort(key=lambda x: x["published"], reverse=True)

    return all_news


if __name__ == "__main__":
    news = fetch_news()
    print(f"Found {len(news)} news items")
    for item in news[:5]:
        print(f"- {item['title']} ({item['source']})")
