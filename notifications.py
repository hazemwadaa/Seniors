# Authored by: The Abdelrhmans
# Purpose: Email & Logging System logic
import datetime
import smtplib
from email.mime.text import MIMEText

# --- 🔒 SYSTEM SENDER CONFIG ---
SYSTEM_EMAIL = "seniors.team.9@gmail.com"  # <--- PUT YOUR GMAIL HERE
SYSTEM_PASSWORD = "nvnc lwyd kzmu rdrf"  # <--- PUT APP PASSWORD HERE

def log_to_file(message):
    current_time = datetime.datetime.now()
    with open("data/history.log", "a") as f:
        f.write(f"[{current_time}] {message}\n")

def send_real_email(subject, body, receiver_list):
    # Check configuration
    if "your_email" in SYSTEM_EMAIL:
        print("[EMAIL] Skipped (Configure SYSTEM_EMAIL in notifications.py)")
        return

    if not receiver_list:
        print("[EMAIL] Skipped (No recipients selected)")
        return

    try:
        print(f"[EMAIL] Connecting to Gmail...")
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(SYSTEM_EMAIL, SYSTEM_PASSWORD)
            
            # Send to everyone in the list
            for receiver in receiver_list:
                msg = MIMEText(body)
                msg['Subject'] = subject
                msg['From'] = SYSTEM_EMAIL
                msg['To'] = receiver
                server.send_message(msg)
                print(f"[EMAIL] Sent to {receiver} ✅")
                
    except Exception as e:
        print(f"[EMAIL ERROR] {e}")

def send_notification(alert_type, location, priority, description, receiver_list=[]):
    msg = f"Alert: {alert_type} at {location}\nDetails: {description}\nPriority: {priority}"
    
    if priority == 1:
        print(f"[CRITICAL] PROCESSING {len(receiver_list)} EMAILS...")
        send_real_email(f"🚨 CRITICAL: {alert_type}", msg, receiver_list)
        log_to_file(f"CRITICAL: {msg}")
        
    elif priority == 2:
        print(f"[WARNING] Logged. (Emails only for Priority 1 in this demo)")
        log_to_file(f"WARNING: {msg}")
        
    else:
        print(f"[INFO] Logged.")
        log_to_file(f"INFO: {msg}")

    return "Processed"