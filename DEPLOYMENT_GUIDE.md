# Streamlit Cloud Deployment Guide

## 1. Prepare GitHub Repository
- Create a new GitHub repo.
- Upload all files so `app.py` is at the repository root.
- Ensure `components/`, `services/`, `pages/`, and `.streamlit/` are also at the root.

## 2. Create Supabase Project
- Create a new Supabase project.
- Open SQL editor and run `sql/schema.sql`.
- Run `sql/materialized_views.sql`.
- Create a bucket or optional tables for notes if needed later.

## 3. Configure Streamlit Secrets
Add the values from `.streamlit/secrets.toml.example` into Streamlit Cloud > App settings > Secrets.

## 4. Deploy on Streamlit Community Cloud
- Go to [https://streamlit.app/](https://streamlit.app/)
- Click **Create app**.
- Select your GitHub repository.
- Branch: `main`
- Main file path: `app.py`
- Deploy.

## 5. Scheduler
Streamlit Cloud does not run cron jobs continuously, so use GitHub Actions.
- Add repository secrets: `APP_URL`, `ADMIN_TOKEN`
- The workflow hits `/refresh` through a secure endpoint or webhook bridge.
- Alternative: run refresh locally and write directly to Supabase.

## 6. Common Fixes
- Import errors: make sure every module folder has `__init__.py`.
- Missing packages: confirm `requirements.txt` and `packages.txt` are at repo root.
- Blank page: confirm secrets are set and `SUPABASE_URL` is correct.
