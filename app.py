import os
import smtplib
import uuid

import qrcode

from urllib.parse import urlparse
from email.message import EmailMessage
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv


# Load private settings from the .env file.
load_dotenv()

app = Flask(__name__)

# Secure application configuration.
app.secret_key = os.getenv("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError(
        "SECRET_KEY is missing. Please configure it in your .env file "
        "or deployment environment variables."
    )


@app.route("/")
def home():
    return render_template("index.html")


# Contact Form
@app.route("/send-message", methods=["POST"])
def send_message():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    if not all([name, email, subject, message]):
        flash("Please complete all fields before sending.", "error")
        return redirect(url_for("home") + "#contact")

    if "@" not in email or "." not in email.split("@")[-1]:
        flash("Please enter a valid email address.", "error")
        return redirect(url_for("home") + "#contact")

    mail_username = os.getenv("MAIL_USERNAME")
    mail_password = os.getenv("MAIL_PASSWORD")

    if not mail_username or not mail_password:
        flash(
            "Email service is not configured. Please try again later.",
            "error"
        )
        return redirect(url_for("home") + "#contact")

    email_message = EmailMessage()
    email_message["Subject"] = f"Portfolio Contact: {subject}"
    email_message["From"] = mail_username
    email_message["To"] = mail_username
    email_message["Reply-To"] = email

    email_message.set_content(
        f"""
You received a new message through your portfolio website.

Name: {name}
Email: {email}
Subject: {subject}

Message:
{message}
"""
    )

    try:
        with smtplib.SMTP_SSL(
            "smtp.gmail.com",
            465,
            timeout=20
        ) as smtp:
            smtp.login(mail_username, mail_password)
            smtp.send_message(email_message)

        flash(
            "Your message has been sent successfully. Thank you!",
            "success"
        )

    except (smtplib.SMTPException, OSError):
        app.logger.exception(
            "Unable to send portfolio contact email."
        )
        flash(
            "Sorry, your message could not be sent right now. "
            "Please try again later.",
            "error"
        )

    return redirect(url_for("home") + "#contact")


# QR Code Generator
@app.route("/generate-qr", methods=["POST"])
def generate_qr():

    website_url = request.form.get("website_url", "").strip()

    if not website_url:
        flash("Please enter a website URL.", "qr_error")
        return redirect(url_for("home") + "#qr-generator")

    if len(website_url) > 2048:
        flash(
            "The URL is too long. Please enter a shorter URL.",
            "qr_error"
        )
        return redirect(url_for("home") + "#qr-generator")

    parsed_url = urlparse(website_url)

    if (
        parsed_url.scheme not in ("http", "https")
        or not parsed_url.hostname
    ):
        flash(
            "Please enter a valid URL starting with "
            "http:// or https://.",
            "qr_error"
        )
        return redirect(url_for("home") + "#qr-generator")

    try:
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4
        )

        qr.add_data(website_url)
        qr.make(fit=True)

        qr_image = qr.make_image(
            fill_color="black",
            back_color="white"
        )

        output_folder = os.path.join(
            app.static_folder,
            "generated"
        )
        os.makedirs(output_folder, exist_ok=True)

        filename = f"qr_{uuid.uuid4().hex}.png"
        output_path = os.path.join(output_folder, filename)

        qr_image.save(output_path)

        return render_template(
            "index.html",
            qr_image=filename
        )

    except Exception:
        app.logger.exception("Unable to generate QR code.")
        flash(
            "Something went wrong while generating your QR code. "
            "Please try again.",
            "qr_error"
        )
        return redirect(url_for("home") + "#qr-generator")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
