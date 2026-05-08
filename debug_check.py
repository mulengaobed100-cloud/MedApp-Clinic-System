import sqlite3
conn = sqlite3.connect('clinic_system.db')
conn.row_factory = sqlite3.Row

# Check all users
print("--- Registered Users ---")
users = conn.execute("SELECT username, name, role, phone_number FROM users").fetchall()
for u in users:
    print(f"User: {u['username']} | Role: {u['role']} | Phone: {u['phone_number']}")

# Check today's appointments
print("\n--- Today's Appointments ---")
import datetime
today = datetime.datetime.now().strftime('%Y-%m-%d')
appts = conn.execute("SELECT * FROM appointments WHERE appt_date = ?", (today,)).fetchall()
for a in appts:
    print(f"Patient: {a['patient_name']} | Time: {a['appt_time']} | Sent Flag: {a['reminder_sent']}")
conn.close()