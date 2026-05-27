import streamlit as st
from dataclasses import dataclass

@dataclass
class Settings:
    supabase_url: str = st.secrets.get('SUPABASE_URL', '')
    supabase_anon_key: str = st.secrets.get('SUPABASE_ANON_KEY', '')
    supabase_service_role_key: str = st.secrets.get('SUPABASE_SERVICE_ROLE_KEY', '')
    telegram_bot_token: str = st.secrets.get('TELEGRAM_BOT_TOKEN', '')
    telegram_chat_id: str = st.secrets.get('TELEGRAM_CHAT_ID', '')
    smtp_host: str = st.secrets.get('SMTP_HOST', '')
    smtp_port: int = int(st.secrets.get('SMTP_PORT', 587))
    smtp_user: str = st.secrets.get('SMTP_USER', '')
    smtp_password: str = st.secrets.get('SMTP_PASSWORD', '')
    smtp_from: str = st.secrets.get('SMTP_FROM', 'alerts@nifty500radar.com')

settings = Settings()
