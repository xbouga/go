import smtplib
import dns.resolver
from email.mime.text import MIMEText

# إعداد البريد
sender_email = "rechnsjfs@charter.net"
receiver_email = "info@coturn.de"
subject = "Test Email via MX"
body = "Hello! This email is sent directly via MX using Python and dnspython."

# استخراج دومين المستلم
domain = receiver_email.split("@")[1]

# البحث عن سجلات MX باستخدام dnspython
try:
    answers = dns.resolver.resolve(domain, 'MX')
    mx_records = sorted([(r.exchange.to_text(), r.preference) for r in answers], key=lambda x: x[1])
    mx_host = mx_records[0][0]  # اختيار MX ذو الأولوية الأعلى
    print(f"Using MX host: {mx_host}")
except Exception as e:
    print(f"DNS lookup error: {e}")
    exit(1)

# إنشاء رسالة البريد
msg = MIMEText(body)
msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = subject

# إرسال البريد عبر MX مباشرة على Port 25
try:
    server = smtplib.SMTP(mx_host, 25)
    server.sendmail(sender_email, receiver_email, msg.as_string())
    server.quit()
    print("Email sent successfully via MX!")
except Exception as e:
    print(f"Error sending email: {e}")
