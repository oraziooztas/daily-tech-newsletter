"""Send newsletter email using Resend."""

import os
from datetime import datetime
from pathlib import Path
import resend


def load_template() -> str:
    """Load the HTML email template."""
    template_path = Path(__file__).parent / "templates" / "newsletter.html"
    return template_path.read_text()


def format_news_html(news_items: list[dict]) -> str:
    """Format news items as HTML."""
    html_parts = []

    for item in news_items:
        html_parts.append(f"""
        <div style="margin-bottom: 24px; padding-bottom: 24px; border-bottom: 1px solid #e5e5e5;">
            <h2 style="margin: 0 0 8px 0; font-size: 18px; color: #1a1a1a;">
                <a href="{item['link']}" style="color: #1a1a1a; text-decoration: none;">{item['title']}</a>
            </h2>
            <p style="margin: 0 0 8px 0; color: #4a4a4a; font-size: 15px; line-height: 1.5;">
                {item['summary']}
            </p>
            <p style="margin: 0; font-size: 13px; color: #888;">
                Fonte: {item['source']} · <a href="{item['link']}" style="color: #0066cc;">Leggi di più →</a>
            </p>
        </div>
        """)

    return "\n".join(html_parts)


def send_newsletter(news_items: list[dict], recipient: str) -> dict:
    """Send the newsletter email."""
    api_key = os.environ.get("RESEND_API_KEY")
    if not api_key:
        raise ValueError("RESEND_API_KEY environment variable not set")

    resend.api_key = api_key

    # Load and populate template
    template = load_template()
    today = datetime.now().strftime("%d %B %Y")

    news_html = format_news_html(news_items)

    html_content = template.replace("{{DATE}}", today).replace("{{NEWS_ITEMS}}", news_html)

    # Send email
    result = resend.Emails.send({
        "from": "Daily Tech Newsletter <onboarding@resend.dev>",
        "to": [recipient],
        "subject": f"Tech & Business Digest - {today}",
        "html": html_content,
    })

    return result


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()

    test_news = [
        {
            "title": "Test News Title",
            "summary": "Questo è un riassunto di test della notizia.",
            "link": "https://example.com",
            "source": "Test Source"
        }
    ]

    recipient = os.environ.get("EMAIL_TO", "test@example.com")
    result = send_newsletter(test_news, recipient)
    print(f"Email sent: {result}")
