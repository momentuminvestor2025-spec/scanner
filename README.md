# Nifty500 Momentum Radar — Streamlit v2

A Streamlit Community Cloud deployable platform for daily Nifty 500 momentum scanning with live data connectors, Supabase persistence, authentication, exports, alerts, backtesting, and a premium institutional UI.

## Included
- Streamlit multipage app with premium dark UI
- Live market data connectors with fallback chain
- Full scanner calculations for Qullamaggie, Minervini, O'Neil, and Consensus
- Supabase/Postgres schema with materialized views
- Email and Telegram alerts
- CSV/XLSX export pipeline
- Custom scanner builder
- Backtesting module
- Simple auth gate using Streamlit session + optional Supabase auth wiring
- Streamlit Community Cloud deployment files
- GitHub Actions daily refresh workflow

## Project Structure
```text
nifty500-momentum-radar-streamlit-v2/
├── app.py
├── requirements.txt
├── packages.txt
├── README.md
├── DEPLOYMENT_GUIDE.md
├── PROJECT_STRUCTURE.txt
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml.example
├── components/
├── pages/
├── services/
├── sql/
└── .github/workflows/
```

## Core Features
- Daily Nifty 500 scan after market close
- Nifty 500 universe sync
- Scanner tabs and stock detail drilldown
- Breadth, sector strength, heatmap, leaderboard
- Watchlists and favorites
- Telegram/email alerts for entries, exits, and RS thresholds
- Historical snapshots and overlap tracking
- Strategy backtesting and custom rule builder

## Quick Start
1. Create a Supabase project.
2. Run `sql/schema.sql` then `sql/materialized_views.sql`.
3. Add secrets from `.streamlit/secrets.toml.example` into Streamlit Cloud.
4. Push this repo to GitHub.
5. Deploy on Streamlit Community Cloud with `app.py` as the main file.
6. Optionally trigger the refresh job using GitHub Actions.
