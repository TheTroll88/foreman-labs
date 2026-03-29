# Foreman Labs

Foreman Labs builds autonomous operator systems that execute, verify, and report with auditable traces.

## Core Product
- Foreman Daemon
- Account and wallet verification pipeline
- Structured audit reporting
- Optional secure vault handoff

## Company Positioning
Automation that proves what it did.

## Contact
- Company: Aegis Signal
- Product line: Foreman Labs

## Proof Email Flow
Once a Gmail account is created, send a proof message with two exclamation marks:

```powershell
$env:GMAIL_ADDRESS="your-new-account@gmail.com"
$env:GMAIL_APP_PASSWORD="your-app-password"
$env:TARGET_EMAIL="your-company-email@domain.com"
$env:EMAIL_SUBJECT="I told you so!!"
python tools/send_gmail_notice.py
```
