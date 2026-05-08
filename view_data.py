import sqlite3

def view_all_data():
    conn = sqlite3.connect('clinic_system.db')
    cursor = conn.cursor()

    print("\n--- RECEPTIONISTS ---")
    receptionists = cursor.execute("SELECT * FROM receptionists").fetchall()
    for r in receptionists:
        print(r)

    print("\n--- DOCTORS ---")
    doctors = cursor.execute("SELECT * FROM doctors").fetchall()
    for d in doctors:
        print(d)

    print("\n--- APPOINTMENTS ---")
    appointments = cursor.execute("SELECT * FROM appointments").fetchall()
    for a in appointments:
        print(a)

    conn.close()

if __name__ == "__main__":
    view_all_data()