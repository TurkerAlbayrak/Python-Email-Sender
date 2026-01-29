import smtplib
from email.mime.text import MIMEText

# Gönderen bilgileri
sender_email = "seninmail@gmail.com"
app_password = "GMAIL_UYGULAMA_SIFRESI"

# Alıcı
receiver_email = "alicimail@gmail.com"

# Mail içeriği
subject = "Python Mail Test"
body = "Merhaba,\n\nBu mail Python ile gönderildi 🙂"

# Mail nesnesi
msg = MIMEText(body)
msg["Subject"] = subject
msg["From"] = sender_email
msg["To"] = receiver_email

# SMTP bağlantısı ve gönderme
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(sender_email, app_password)
    server.send_message(msg)

print("Mail başarıyla gönderildi!")

# Geliştirilebilir