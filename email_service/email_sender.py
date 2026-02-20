import smtplib
from email.message import EmailMessage
from config import EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER


def send_prescription_email(pdf_path: str):
    msg = EmailMessage()
    msg["Subject"] = "AI-Generated Medical Prescription"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    msg.set_content(
        "Please find attached the AI-generated prescription.\n\n"
        "This is for educational purposes only.\n"
        "Consult a licensed medical professional before use."
    )

    with open(pdf_path, "rb") as f:
        pdf_data = f.read()

    msg.add_attachment(
        pdf_data,
        maintype="application",
        subtype="pdf",
        filename="AI_Prescription.pdf"
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
