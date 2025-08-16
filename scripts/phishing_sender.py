"""
Educational demo script: creates a sample phishing-style .eml file locally.
Does NOT send email. Safe for portfolio purposes.
"""
from email.message import EmailMessage
from pathlib import Path

def build_sample_email():
    msg = EmailMessage()
    msg["From"] = "PayPal Support <support@paypaI.com>"  # note the spoofed 'I' vs 'l' trick
    msg["To"] = "test@lab.local"
    msg["Subject"] = "Your account has been locked – action required"
    body = (
        "Dear user,\n\n"
        "We detected unusual activity. To restore access, verify at:\n"
        "https://bit.ly/fake-verify\n\n"
        "Thank you,\nPayPal Security"
    )
    msg.set_content(body)
    return msg

if __name__ == "__main__":
    out = Path("samples/phishing_email.eml")
    out.parent.mkdir(parents=True, exist_ok=True)
    msg = build_sample_email()
    out.write_text(msg.as_string(), encoding="utf-8")
    print(f"Sample email written to {out}")
