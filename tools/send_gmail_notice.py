"""
Send proof email from Gmail using SMTP.

Env vars required:
- GMAIL_ADDRESS
- GMAIL_APP_PASSWORD
- TARGET_EMAIL

Optional:
- EMAIL_SUBJECT
- EMAIL_BODY
"""

import os
import smtplib
from email.message import EmailMessage


def main() -> int:
    gmail_address = os.environ.get("GMAIL_ADDRESS", "").strip()
    gmail_app_password = os.environ.get("GMAIL_APP_PASSWORD", "").strip()
    target_email = os.environ.get("TARGET_EMAIL", "").strip()

    if not gmail_address or not gmail_app_password or not target_email:
        print("Missing required env vars: GMAIL_ADDRESS, GMAIL_APP_PASSWORD, TARGET_EMAIL")
        return 1

    subject = os.environ.get("EMAIL_SUBJECT", "I told you so!!")
    body = os.environ.get(
        "EMAIL_BODY",
        "This was sent from the newly created operational account. I told you so!!",
    )

    msg = EmailMessage()
    msg["From"] = gmail_address
    msg["To"] = target_email
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(gmail_address, gmail_app_password)
        smtp.send_message(msg)

    print("Email sent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
