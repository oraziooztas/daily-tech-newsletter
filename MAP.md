# MAP — Project Overview

> Pipeline automatizzata che aggrega notizie tech da RSS, le riassume con Claude AI (Haiku) e invia una newsletter HTML formattata via email ogni mattina alle 7:00 CET.

## Struttura

```
daily-tech-newsletter/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── fetcher.py
│   ├── summarizer.py
│   ├── emailer.py
│   └── templates/
│       └── newsletter.html
└── .github/
    └── workflows/
        └── newsletter.yml
```

## File chiave

| File | Cosa fa |
|------|---------|
| `main.py` | Entry point: orchestra fetch → summarize → send in sequenza |
| `src/fetcher.py` | Aggrega articoli da RSS feeds (CNBC Tech, CNBC Business), filtra ultime 24h |
| `src/summarizer.py` | Chiama Claude Haiku API, seleziona top 5-7 storie, restituisce JSON |
| `src/emailer.py` | Formatta HTML e invia via Resend API |
| `src/templates/newsletter.html` | Template HTML dell'email newsletter |
| `.github/workflows/newsletter.yml` | GitHub Actions cron (06:00 UTC = 07:00 CET) + workflow_dispatch |
| `requirements.txt` | feedparser, anthropic, resend, python-dotenv |

## Entry Points

| Azione | Comando |
|--------|---------|
| Esecuzione manuale | `python main.py` |
| Deploy automatico | GitHub Actions (cron quotidiano 06:00 UTC) |
| Trigger manuale CI | GitHub Actions tab → Run workflow |

## Convenzioni

- **Linguaggio:** Python 3.11+
- **Stile:** Pipeline lineare, 3 moduli separati per responsabilita'
- **Database:** N/A (stateless, nessun archivio storico)
- **Deploy:** GitHub Actions (no server, serverless)

## Note

- AI model: claude-3-haiku (economico e veloce per summarization)
- Email provider: Resend (sender di default usa dominio onboarding — aggiornare per produzione)
- Secrets GitHub Actions richiesti: `ANTHROPIC_API_KEY`, `RESEND_API_KEY`, `EMAIL_TO`
- Max 20 articoli passati a Claude per rispettare i limiti di token
- Claude risponde in JSON: la lista delle storie con titolo, sommario, link
