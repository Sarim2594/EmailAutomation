import smtplib
import ssl
import csv
import re
from email.message import EmailMessage
import time
import json

def send_emails(config_path, recipients_path, template_path):
    # config.json
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    smtp_host = cfg["smtp_host"]
    smtp_port = cfg["smtp_port"]
    smtp_user = cfg["smtp_user"]
    smtp_pass = cfg["smtp_password"]
    from_email = cfg.get("from_email", smtp_user)
    from_name = cfg.get("from_name", "")
    use_ssl = cfg.get("use_ssl", True)
    rate_limit = cfg.get("rate_limit_seconds", 0.5)

    # template.html
    with open(template_path, "r", encoding="utf-8") as f:
        html_template = f.read()
    match = re.search(r"<!--\s*SUBJECT:(.*?)-->", html_template)
    if match:
        subject_template = match.group(1).strip()
    else:
        subject_template = "Hello!"

    # recipients.csv
    with open(recipients_path, newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        recipients = list(reader)

    # smtp setup
    context = ssl.create_default_context()
    if use_ssl:
        server = smtplib.SMTP_SSL(smtp_host, smtp_port, context=context)
    else:
        server = smtplib.SMTP(smtp_host, smtp_port)
        server.starttls(context=context)
    server.login(smtp_user, smtp_pass)
    
    # send emails
    for row in recipients:
        subject = subject_template.format(**row)
        html_body = html_template.format(**row)
        text_body = "Your email client does not support HTML."
        msg = EmailMessage()
        msg["From"] = f"{from_name} <{from_email}>" if from_name else from_email
        msg["To"] = row["email"]
        msg["Subject"] = subject
        msg.set_content(text_body)
        msg.add_alternative(html_body, subtype="html")
        try:
            server.send_message(msg)
            print(f"✅ Sent to {row['email']}")
        except Exception as e:
            print(f"❌ Failed to {row['email']}: {e}")
        time.sleep(rate_limit)

    server.quit()



send_emails(config_path="config.json", recipients_path="recipients.csv", template_path="template.html")