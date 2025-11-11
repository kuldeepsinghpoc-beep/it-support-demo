import smtplib
from email.mime.text import MIMEText

class EmailService:
    def __init__(self):
        self.smtp_host = "smtp.sendgrid.net"
        self.smtp_port = 587
    
    def send_email(self, to, subject, body):
        # BUG: No connection retry logic!
        # BUG: Creating new connection for each email is inefficient
        server = smtplib.SMTP(self.smtp_host, self.smtp_port)
        server.starttls()
        server.login("apikey", "SG.xxx")
        
        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = "noreply@example.com"
        msg['To'] = to
        
        server.send_message(msg)
        server.quit()
