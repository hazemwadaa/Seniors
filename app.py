# Authored by: Ziad & Haroun
# Purpose: Main API Server & Logic Controller
from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import sys
import datetime
import os
import json

# --- IMPORT NOTIFICATIONS ---
try:
    from notifications import send_notification
except ImportError:
    print("[ERROR] Missing notifications.py")
    sys.exit(1)

app = Flask(__name__)

# --- CONFIGURATION ---
CONTACTS_FILE = 'data/contacts.json'
COOLDOWN_SECONDS = 30
last_seen = {}

# --- LOAD AI MODELS ---
try:
    model = joblib.load('models/priority_model.pkl')
    type_encoder = joblib.load('models/type_encoder.pkl')
    loc_encoder = joblib.load('models/loc_encoder.pkl')
except:
    print("[ERROR] Models missing. Please run train_brain.py first.")
    sys.exit(1)

# --- HELPER: CONTACTS MANAGER ---
def get_contacts():
    if not os.path.exists(CONTACTS_FILE): return []
    with open(CONTACTS_FILE, 'r') as f: return json.load(f)

def save_contacts(lst):
    with open(CONTACTS_FILE, 'w') as f: json.dump(lst, f)

# --- ROUTE: DASHBOARD ---
@app.route('/')
def home():
    if not os.path.exists('data/training_data.csv'): return "Error: Data missing"
    df = pd.read_csv('data/training_data.csv')
    
    # Build the Smart Dropdown Map
    data_map = {}
    for t in sorted(df['alert_type'].unique()):
        data_map[t] = sorted(df[df['alert_type'] == t]['location'].unique())
        
    return render_template('index.html', data_map=data_map)

# --- ROUTES: ADDRESS BOOK API ---
@app.route('/get-emails', methods=['GET'])
def get_emails_r(): return jsonify(get_contacts())

@app.route('/add-email', methods=['POST'])
def add_email_r():
    email = request.json.get('email')
    contacts = get_contacts()
    if email and email not in contacts:
        contacts.append(email)
        save_contacts(contacts)
    return jsonify({"status": "success"})

@app.route('/delete-email', methods=['POST'])
def del_email_r():
    email = request.json.get('email')
    contacts = get_contacts()
    if email in contacts:
        contacts.remove(email)
        save_contacts(contacts)
    return jsonify({"status": "success"})

# --- ROUTE: RECEIVE ALERT ---
@app.route('/receive-alert', methods=['POST'])
def receive_alert():
    try:
        data = request.get_json()
        alert_type = data.get('type')
        location = data.get('location')
        description = data.get('description', '')
        # If None, it means Universal Mode. If [] (empty list), it means Select Mode (0 people).
        specific_recipients = data.get('recipients', None)

        # 1. SPAM FILTER
        alert_id = f"{alert_type}_{location}"
        now = datetime.datetime.now()
        if alert_id in last_seen:
            diff = (now - last_seen[alert_id]).total_seconds()
            if diff < COOLDOWN_SECONDS:
                rem = int(COOLDOWN_SECONDS - diff)
                msg = f"SPAM BLOCKED. Wait {rem}s."
                return jsonify({"status": "ignored", "priority": 3, "log": msg, "error": msg}), 200
        last_seen[alert_id] = now

        # 2. AI PREDICTION
        t_code = type_encoder.transform([alert_type])[0]
        l_code = loc_encoder.transform([location])[0]
        prio = int(model.predict(pd.DataFrame([[t_code, l_code]], columns=['type_code','loc_code']))[0])

        # 3. DETERMINE RECIPIENTS
        final_list = []
        if specific_recipients is not None:
            final_list = specific_recipients # Select Mode (Can be empty -> Log Only)
        else:
            final_list = get_contacts() # Universal Mode (Send All)

        # 4. ACTION
        send_notification(alert_type, location, prio, description, final_list)

        # 5. LOG RESULT
        timestamp = now.strftime("%H:%M:%S")
        status = "(Log Only)" if not final_list else f"(Sent to {len(final_list)})"
        log_msg = f"[{timestamp}] {alert_type} at {location} -> P{prio} {status}"
        print(f"[SENT] {log_msg}")

        return jsonify({"status": "success", "priority": prio, "log": log_msg}), 200

    except Exception as e:
        print(f"[ERROR] {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)