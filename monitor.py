import psutil
import time
import smtplib
from email.mime.text import MIMEText


# EMAIL CONFIG

EMAIL_SENDER = "johnpiklis@gmail.com"
EMAIL_PASSWORD = "cqcm mgpr nyvz xrpl"
EMAIL_RECEIVER = "johnpiklis@gmail.com"


# SYSTEM STATS

def get_system_stats():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('C:\\').percent,
        "uptime": time.time() - psutil.boot_time()
    }


# EMAIL FUNCTION

def send_email(message):
    msg = MIMEText(message)
    msg["Subject"] = "Server Alert"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)

# ALERT LOGIC

last_alert_time = 0

def check_alerts(stats):
    global last_alert_time
    alerts = []

    if stats["cpu"] > 80:
        alerts.append("High CPU usage")

    if stats["memory"] > 80:
        alerts.append("High Memory usage")

    if stats["disk"] > 80:
        alerts.append("High Disk usage")

    #  SEND EMAIL HERE
    if alerts and time.time() - last_alert_time > 120:
        for alert in alerts:
            send_email(alert)
        last_alert_time = time.time()

    return alerts