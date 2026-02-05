#!/usr/bin/env python3

import psutil
import smtplib
import os
from email.mime.text import MIMEText

CPU_THRESHOLD = 90
RAM_THRESHOLD = 90

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_FROM = "your_email@company.com"
EMAIL_TO = "app_owner@company.com"

EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD")
if not EMAIL_PASSWORD:
    raise RuntimeError("EMAIL_PASSWORD environment variable not set")

def send_alert(cpu, ram):
    subject = "Server Alert: High Resource Usage"
    body = f"""
    Warning: Your server is experiencing high resource usage.

    CPU Usage: {cpu}%
    RAM Usage: {ram}%

    Please investigate the issue.
    """

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_FROM
    msg["To"] = EMAIL_TO

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_FROM, EMAIL_PASSWORD)
        server.sendmail(EMAIL_FROM, EMAIL_TO, msg.as_string())
        server.quit()
        print("Alert email sent.")
    except Exception as e:
        print(f"Failed to send email: {e}")

def main():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent

    if cpu > CPU_THRESHOLD or ram > RAM_THRESHOLD:
        send_alert(cpu, ram)

if __name__ == "__main__":
    main()