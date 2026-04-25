========================================================================
PROJECT: Intelligent Alert & Response Management System (I.A.R.M.S)
TEAM:    Seniors (Team 9)
MEMBERS: Hossam, Haroun, Ziad, Abdelrhman Farag, Abdelrhman Mohamed
========================================================================

1. PROJECT OVERVIEW
-------------------
Modern systems generate too many alerts, causing "Alert Fatigue" where admins 
ignore important warnings. We built an intelligent system that:
1. Uses AI (Random Forest) to classify alerts by priority (Critical vs Info).
2. Prevents spam using a cooldown algorithm.
3. Allows admins to manage who receives notifications via a professional 
   "Address Book" dashboard.

2. REQUIREMENTS & INSTALLATION
------------------------------
1. Install Python Libraries:
   pip install -r requirements.txt

2. File Setup:
   Ensure you have a folder named 'data' containing 'training_data.csv'.
   (The system will auto-generate 'contacts.json' and 'history.log').

3. HOW TO RUN
-------------
Step 1: Train the Brain (Hossam's Logic)
   Run: python train_brain.py
   > This reads the CSV and generates the AI models in the 'models/' folder.

Step 2: Start the Server (The Postman)
   Run: python app.py
   > The server will start on http://127.0.0.1:5000

Step 3: Open Dashboard
   Open your browser and go to the local address above.

3. KEY FEATURES
----------------
[NEW] Dual-Mode Notification:
   - "Universal Mode": One-click broadcast to ALL saved contacts.
   - "Select Mode": Pick specific people from a list.
   - "Log Only": If 0 people are selected, the system logs the alert 
     internally without sending emails (Silent Mode).

[NEW] Address Book Manager:
   - Add/Remove email contacts directly from the Web UI.
   - Contacts are saved permanently in 'data/contacts.json'.

[NEW] Pro UI/UX:
   - Dark Theme with Grid Layout.
   - Custom "Click-to-Select" rows (No tiny checkboxes).
   - "Smart Dropdowns" that filter locations based on alert type.

[CORE] AI Priority Engine:
   - Priority 1 (Critical): Fire, Gas Leaks (Triggers Emails).
   - Priority 2 (Warning): Door Open, Temperature High.
   - Priority 3 (Info): Offline status, Maintenance.

[CORE] Spam Protection:
   - Identical alerts from the same location are blocked for 30 seconds.

4. PROJECT STRUCTURE & OWNERSHIP
--------------------------------
- app.py .............. [Ziad & Haroun] Main Flask Server & API Routes.
- templates/index.html  [Ziad & Haroun] The Frontend Dashboard & JS Logic.
- train_brain.py ...... [Hossam] Machine Learning Script (Random Forest).
- notifications.py .... [The Abdelrhmans] Email sending & File Logging logic.
- data/contacts.json .. [System] Stores the address book list.

5. CHALLENGES WE SOLVED
-----------------------
1. Challenge: "Alert Fatigue" (Too many emails).
   Solution: We implemented a "Select Mode" so admins can choose to only 
   log an event without bothering the safety team via email.

2. Challenge: Data Persistence.
   Solution: We moved from hardcoded email lists to a JSON-based storage 
   system. Contacts added on the website are saved even after restart.

3. Challenge: UI Usability.
   Solution: Standard HTML checkboxes were too small. We used CSS to make 
   the entire contact row clickable with a visual "Green Glow" for better UX.

6. FUTURE IMPROVEMENTS
----------------------
- Add SMS notifications using Twilio API.
- Implement a User Login System for the Dashboard.
- Connect to a real SQL Database for handling thousands of logs.

========================================================================
END OF README
========================================================================