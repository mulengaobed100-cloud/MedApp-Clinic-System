import sqlite3
import datetime
import time
from sms_handler import send_sms

def get_db_connection():
    conn = sqlite3.connect('clinic_system.db')
    conn.row_factory = sqlite3.Row
    return conn

def check_and_send_reminders():
    conn = get_db_connection()
    now = datetime.datetime.now()
    today = now.strftime('%Y-%m-%d')
    
    start_time = (now + datetime.timedelta(minutes=30)).strftime('%H:%M')
    end_time = (now + datetime.timedelta(minutes=90)).strftime('%H:%M')

    query = """
        SELECT a.*, u.phone_number AS doctor_phone, u.name AS doctor_name 
        FROM appointments a
        JOIN users u ON a.assigned_doctor = u.username
        WHERE a.appt_date = ? 
        AND a.appt_time >= ?
        AND a.appt_time <= ?
        AND a.reminder_sent = 0
    """
    
    appointments = conn.execute(query, (today, start_time, end_time)).fetchall()

    for appt in appointments:
        conn.execute('UPDATE appointments SET reminder_sent = 1 WHERE id = ?', (appt['id'],))
        conn.commit()

        p_msg = f"Katondo Clinic Reminder: Hello {appt['patient_name']}, your appointment with Dr. {appt['doctor_name']} is in 1 hour ({appt['appt_time']})."
        d_msg = f"MedApp Alert: Dr. {appt['doctor_name']}, you have an appointment with patient {appt['patient_name']} in 1 hour ({appt['appt_time']})."

        try:
            send_sms(appt['phone_number'], p_msg)
            if appt['doctor_phone']:
                send_sms(appt['doctor_phone'], d_msg)
        except:
            pass

    conn.close()

if __name__ == "__main__":
    while True:
        check_and_send_reminders()
        time.sleep(60)