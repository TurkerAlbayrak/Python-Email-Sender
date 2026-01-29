📧 Python Gmail Mail Sender

Python kullanarak Gmail üzerinden e-posta göndermeyi sağlayan basit ve öğretici bir uygulama.

Bu proje:

Python standart kütüphanelerini kullanır

Ekstra paket gerektirmez

Yeni başlayanlar için uygundur

🚀 Özellikler

Gmail SMTP ile mail gönderme

Konu ve mesaj içeriği belirleme

Güvenli bağlantı (TLS)

Basit ve anlaşılır kod yapısı

🛠️ Gereksinimler

Python 3.7+

Gmail hesabı

Gmail Uygulama Şifresi (normal şifre değil!)

📂 Proje Yapısı
python-email-sender/
│
├── python_email_sender.py
└── README.md

📌 Kurulum
1️⃣ Projeyi klonla
```
git clone https://github.com/kullaniciadi/python-email-sender.git
```
```
cd python-gmail-sender
```

2️⃣ Gmail Uygulama Şifresi Al

Google Hesabı → Güvenlik → 2 Adımlı Doğrulama → Uygulama Şifreleri

📌 Bu adım zorunludur, normal Gmail şifresi çalışmaz.

▶️ Kullanım
1️⃣ python-email-sender.py dosyasını aç

Aşağıdaki alanları kendine göre doldur:
```
sender_email = "seninmail@gmail.com"
app_password = "GMAIL_UYGULAMA_SIFRESI"
receiver_email = "alicimail@gmail.com"
```

2️⃣ Mail içeriğini düzenle
```
subject = "Python Mail Test"
body = "Merhaba,\n\nBu mail Python ile gönderildi 🙂"
```

3️⃣ Programı çalıştır
```
python mail_sender.py
```
Başarılıysa:

Mail başarıyla gönderildi!

🧠 Kod Açıklaması (Detaylı)
```
import smtplib
from email.mime.text import MIMEText


➡️ SMTP bağlantısı ve mail içeriği oluşturmak için kullanılır.

sender_email = "seninmail@gmail.com"
app_password = "GMAIL_UYGULAMA_SIFRESI"


➡️ Gönderen mail adresi ve uygulama şifresi.

msg = MIMEText(body)
msg["Subject"] = subject
msg["From"] = sender_email
msg["To"] = receiver_email


➡️ Mail içeriği ve başlık bilgileri.

with smtplib.SMTP("smtp.gmail.com", 587) as server:


➡️ Gmail SMTP sunucusuna bağlanır.

server.starttls()


➡️ Güvenli bağlantı başlatır (TLS).

server.login(sender_email, app_password)
server.send_message(msg)
```

➡️ Hesaba giriş yapar ve maili gönderir.

⚠️ Olası Hatalar & Çözümler
❌ SMTPAuthenticationError

✔️ Uygulama şifresi yanlış
✔️ 2 adımlı doğrulama kapalı olabilir

❌ Mail gelmiyor ama hata yok

✔️ Spam klasörünü kontrol et
✔️ Alıcı mail adresi doğru mu bak

🔒 Güvenlik Uyarısı

❗ Şifreni GitHub’a yükleme

Önerilen yöntem:

.env dosyası

veya environment variable kullanmak

import os

sender_email = os.getenv("MAIL_ADDRESS")
app_password = os.getenv("MAIL_PASSWORD")

🧩 Geliştirilebilir Özellikler

📎 Dosya eki

📨 HTML mail

👥 Çoklu alıcı

🖥️ GUI (Tkinter / PyQt)

🔁 Otomatik mail botu

📜 Lisans

MIT License
İstediğin gibi kullanabilir ve geliştirebilirsin.
