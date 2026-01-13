import smtplib
from email.mime.text import MIMEText
from app.config import settings

async def send_email(to_email: str, subject: str, body: str):
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = settings.EMAIL_USER
    msg['To'] = to_email

    with smtplib.SMTP(settings.EMAIL_SERVER, settings.EMAIL_PORT) as server:
        server.starttls()
        server.login(settings.EMAIL_USER, settings.EMAIL_PASSWORD)
        server.send_message(msg)
