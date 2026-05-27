import requests
import smtplib
from email.mime.text import MIMEText
from services.config import settings

def send_telegram(message: str):
    if not settings.telegram_bot_token or not settings.telegram_chat_id:
        return False
    url = f"https://api.telegram.org/bot{settings.telegram_bot_token}/sendMessage"
    requests.post(url, json={'chat_id': settings.telegram_chat_id, 'text': message}, timeout=20)
    return True

def send_email(subject: str, body: str, recipient: str):
    if not settings.smtp_host or not recipient:
        return False
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = settings.smtp_from
    msg['To'] = recipient
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
        server.starttls()
        if settings.smtp_user:
            server.login(settings.smtp_user, settings.smtp_password)
        server.sendmail(settings.smtp_from, [recipient], msg.as_string())
    return True
