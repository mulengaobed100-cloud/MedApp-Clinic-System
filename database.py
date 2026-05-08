import sqlite3

def init_db():
    conn = sqlite3.connect('clinic_system.db')
    cursor = conn.cursor()

    cursor.execute('DROP TABLE IF EXISTS appointments')
    cursor.execute('DROP TABLE IF EXISTS users')

    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            phone_number TEXT,
            specialization TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            phone_number TEXT NOT NULL,
            appt_date TEXT NOT NULL,
            appt_time TEXT NOT NULL,
            assigned_doctor TEXT NOT NULL,
            reminder_sent INTEGER DEFAULT 0
        )
    ''')

    cursor.execute('''
        INSERT INTO users (username, password, name, role) 
        VALUES (?, ?, ?, ?)
    ''', ('admin', 'admin123', 'System Administrator', 'admin'))

    conn.commit()
    conn.close()
    print("Database restructured. Admin: admin | Pass: admin123")

if __name__ == '__main__':
    init_db()