"""The real mail adapter, over SMTP."""
import smtplib
from email.message import EmailMessage


class SmtpMailer:
    def __init__(self, host, port=25, sender="shop@example.test"):
        self.host = host
        self.port = port
        self.sender = sender

    def send(self, to, subject, body):
        message = EmailMessage()
        message["From"] = self.sender
        message["To"] = to
        message["Subject"] = subject
        message.set_content(body)
        with smtplib.SMTP(self.host, self.port) as server:
            server.send_message(message)
