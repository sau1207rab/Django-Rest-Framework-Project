import smtplib
from email.message import EmailMessage
from config import EMAIL_ADDRESS, EMAIL_PASSWORD

def send_email(receiver, subject, body):
    msg = EmailMessage()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = receiver
    msg['Subject'] = subject
    msg.add_alternative("""
    <html>
        <body>
            <h2 style="color:blue;">Hello!</h2>
            <p>This is an <b>HTML email</b> sent using Python.</p>
        </body>
    </html>
    """, subtype='html')


    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    send_email(
        receiver="saurabhrewsan@gmail.com",
        subject="Test Email",
        body="This is a test email sent using Python 🙂"
    )
