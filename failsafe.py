#!/usr/bin/env python3
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

SMTP_SERVER = "smtp.mail.me.com"
SMTP_PORT = 587
ICLOUD_EMAIL = os.environ["ICLOUD_EMAIL"]
APP_PASSWORD = os.environ["APP_PASSWORD"]
TRIGGER_SUBJECT = os.environ["TRIGGER_SUBJECT"]

def email():
    msg = EmailMessage()
    msg["Subject"] = TRIGGER_SUBJECT
    msg["From"] = ICLOUD_EMAIL
    msg["To"] = ICLOUD_EMAIL
    msg.set_content("Failsafe triggered.")

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(ICLOUD_EMAIL, APP_PASSWORD)
        server.send_message(msg)

#async def shutdown(tunnel):
#    async with DiagnosticsService(tunnel) as diagnostics:
##        await diagnostics.shutdown() # Main
#        await diagnostics.sleep() # Testing

if __name__ == "__main__":
    email()
