# DEVLOG

Log cronologico di decisioni, problemi e lezioni per questo progetto.

---

## [2026-02-18] — Sync docs iniziale

**Cosa fatto:**
- Pipeline newsletter completamente funzionale e deployata su GitHub Actions
- Flusso: RSS feeds → Claude AI (Haiku) summarization → HTML email via Resend
- Cron schedulato ogni giorno alle 7:00 CET (06:00 UTC) con `workflow_dispatch` per trigger manuale
- 3 moduli core: `fetcher.py` (RSS), `summarizer.py` (Claude), `emailer.py` (Resend)
- Template HTML custom in `src/templates/newsletter.html`
- Repository con git history — progetto pubblicato su GitHub

**Decisioni prese:**
- Claude Haiku (claude-3-haiku) come modello AI — buon compromesso costo/velocita' per task di summarization quotidiana
- Resend come provider email (non SendGrid/Mailchimp) — API semplice, piano free generoso
- feedparser per parsing RSS — libreria stabile e senza dipendenze complesse
- Top 5-7 storie selezionate dal modello su max 20 articoli recenti (limite token)
- GitHub Actions per scheduling — zero infrastruttura da gestire, gratuito
- Output Claude parsato come JSON (con fallback per codice markdown wrappato)

**Problemi incontrati:**
- Nessuno (sync iniziale)

**Lezioni apprese:**
- Limitare input a 20 articoli e' necessario per stare nei limiti di token di Haiku
- Il sender email usa il dominio onboarding di Resend di default — va aggiornato con un dominio verificato per produzione
- GitHub Actions secrets necessari: ANTHROPIC_API_KEY, RESEND_API_KEY, EMAIL_TO

**Prossimi passi:**
- Aggiungere piu' feed RSS (attualmente solo CNBC Tech e Business)
- Verificare un dominio custom su Resend per il sender address
- Considerare salvataggio storico newsletter (es. Supabase o S3)
- Aggiungere piu' categorie (es. AI, crypto, startup)
