"""Summarize news using Claude API."""

import json
import os
from anthropic import Anthropic
from typing import TypedDict


class SummarizedNews(TypedDict):
    title: str
    summary: str
    link: str
    source: str


SYSTEM_PROMPT = """Sei un editor di newsletter tech e business. Il tuo compito è:
1. Selezionare le 5-7 notizie più importanti e rilevanti
2. Scrivere un riassunto conciso in italiano per ogni notizia (2-3 frasi)
3. Mantenere un tono professionale ma accessibile

Rispondi SOLO con un JSON valido nel seguente formato:
{
  "news": [
    {
      "title": "Titolo originale",
      "summary": "Riassunto in italiano della notizia...",
      "link": "URL originale",
      "source": "Nome fonte"
    }
  ]
}"""


def summarize_news(news_items: list[dict]) -> list[SummarizedNews]:
    """Use Claude to select and summarize the top news."""
    if not news_items:
        return []

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY environment variable not set")

    client = Anthropic(api_key=api_key)

    # Format news for the prompt
    news_text = "\n\n".join([
        f"TITOLO: {item['title']}\n"
        f"FONTE: {item['source']}\n"
        f"DESCRIZIONE: {item['description']}\n"
        f"LINK: {item['link']}"
        for item in news_items[:20]  # Limit to 20 items
    ])

    user_prompt = f"""Ecco le notizie di oggi da analizzare:

{news_text}

Seleziona le 5-7 più importanti e riassumile in italiano."""

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}]
    )

    # Parse JSON response
    response_text = response.content[0].text

    # Handle potential markdown code blocks
    if "```json" in response_text:
        response_text = response_text.split("```json")[1].split("```")[0]
    elif "```" in response_text:
        response_text = response_text.split("```")[1].split("```")[0]

    result = json.loads(response_text.strip())
    return result.get("news", [])


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()

    from fetcher import fetch_news

    news = fetch_news()
    print(f"Fetched {len(news)} items, summarizing...")

    summaries = summarize_news(news)
    for item in summaries:
        print(f"\n{item['title']}")
        print(f"  {item['summary']}")
