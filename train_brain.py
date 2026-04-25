# Authored by: Hossam
# Purpose: Training the AI Model
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os

if not os.path.exists('models'): os.makedirs('models')

# 1. LOAD DATA
try:
    df = pd.read_csv('data/training_data.csv')
    print(f"[INFO] Loaded {len(df)} rows.")
except:
    print("[ERROR] CSV not found.")
    exit()

# 2. ENCODE
le_type = LabelEncoder()
df['type_code'] = le_type.fit_transform(df['alert_type'])
le_loc = LabelEncoder()
df['loc_code'] = le_loc.fit_transform(df['location'])

# 3. TRAIN
X = df[['type_code', 'loc_code']]
y = df['priority']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("[INFO] Training...")
brain = RandomForestClassifier(n_estimators=100)
brain.fit(X_train, y_train)

# 4. REPORT
acc = accuracy_score(y_test, brain.predict(X_test)) * 100
print(f"[REPORT] Accuracy: {acc:.2f}%")

# 5. SAVE
joblib.dump(brain, 'models/priority_model.pkl')
joblib.dump(le_type, 'models/type_encoder.pkl')
joblib.dump(le_loc, 'models/loc_encoder.pkl')
print("[SUCCESS] Model Saved.")