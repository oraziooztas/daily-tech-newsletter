# Daily Tech Newsletter

An automated pipeline that fetches tech and business news from RSS feeds, generates AI-powered summaries using Claude, and delivers a formatted HTML newsletter via email -- all scheduled through GitHub Actions.

## Features

- Aggregates news from multiple RSS feeds (CNBC Technology, CNBC Business)
- Filters articles to only include the last 24 hours of coverage
- Uses Claude AI (Haiku) to select the top 5-7 most relevant stories and summarize them
- Generates a professionally formatted HTML email newsletter
- Sends the digest via Resend email API
- Fully automated via GitHub Actions with daily cron scheduling (7:00 AM CET)
- Manual trigger support for on-demand newsletter generation

## Tech Stack

- **Language:** Python 3.11
- **AI:** Anthropic Claude API (claude-3-haiku)
- **Email:** Resend API
- **RSS Parsing:** feedparser
- **Scheduling:** GitHub Actions (cron)
- **Template:** Custom HTML email template

## Getting Started

### Prerequisites

- Python >= 3.11
- Anthropic API key
- Resend API key
- Recipient email address

### Installation

```bash
git clone <repository-url>
cd daily-tech-newsletter
pip install -r requirements.txt
```

### Configuration

Set the following environment variables:

```bash
export ANTHROPIC_API_KEY="your-anthropic-api-key"
export RESEND_API_KEY="your-resend-api-key"
export EMAIL_TO="recipient@example.com"
```

### Running Locally

```bash
python main.py
```

### Automated Deployment

The included GitHub Actions workflow runs the newsletter daily at 6:00 UTC (7:00 CET). Add your API keys as repository secrets:

- `ANTHROPIC_API_KEY`
- `RESEND_API_KEY`
- `EMAIL_TO`

You can also trigger it manually from the Actions tab using `workflow_dispatch`.

## Project Structure

```
daily-tech-newsletter/
├── main.py                              # Entry point - orchestrates the pipeline
├── src/
│   ├── fetcher.py                       # RSS feed aggregation and filtering
│   ├── summarizer.py                    # Claude AI summarization logic
│   ├── emailer.py                       # Resend email formatting and delivery
│   └── templates/
│       └── newsletter.html              # HTML email template
├── .github/
│   └── workflows/
│       └── newsletter.yml               # GitHub Actions cron workflow
├── requirements.txt
└── .gitignore
```

## Notes

- The summarizer limits input to the 20 most recent articles to stay within token limits.
- RSS feed sources can be easily extended by adding entries to the `RSS_FEEDS` dictionary in `fetcher.py`.
- The email sender address uses Resend's onboarding domain by default -- update it in `emailer.py` for production use with a verified domain.
- Claude's response is parsed as JSON; the code handles both raw JSON and markdown-wrapped code blocks.
