#!/usr/bin/env python3
"""Daily Tech Newsletter - Main entry point."""

import os
import sys

from src.fetcher import fetch_news
from src.summarizer import summarize_news
from src.emailer import send_newsletter


def main():
    """Fetch news, summarize with Claude, and send newsletter."""
    print("Starting Daily Tech Newsletter...")

    # Get recipient email
    recipient = os.environ.get("EMAIL_TO")
    if not recipient:
        print("ERROR: EMAIL_TO environment variable not set")
        sys.exit(1)

    # Step 1: Fetch news
    print("Fetching news from RSS feeds...")
    news_items = fetch_news(hours=24)
    print(f"Found {len(news_items)} news items")

    if not news_items:
        print("No news items found, skipping newsletter")
        sys.exit(0)

    # Step 2: Summarize with Claude
    print("Summarizing news with Claude...")
    summarized = summarize_news(news_items)
    print(f"Selected {len(summarized)} top stories")

    if not summarized:
        print("No summaries generated, skipping newsletter")
        sys.exit(0)

    # Step 3: Send email
    print(f"Sending newsletter to {recipient}...")
    result = send_newsletter(summarized, recipient)
    print(f"Newsletter sent successfully! ID: {result.get('id', 'N/A')}")


if __name__ == "__main__":
    main()
