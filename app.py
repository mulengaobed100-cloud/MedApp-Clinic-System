from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import datetime
from sms_handler import send_sms

app = Flask(__name__)
app.secret_key = 'medapp_secret_key'

def get_db_connection():
    conn = sqlite3.connect('clinic_system.db')
    conn.row_factory = sqlite3.Row
    return conn

def login_required(role=None):
    if 'user_id' not in session: return False
    if role and session.get('role') != role: return False
    return True

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/login_page')
def login_page():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username, password = request.form['username'], request.form['password']
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password)).fetchone()
    conn.close()
    if user:
        session['user_id'] = user['username']
        session['user_name'] = user['name']
        session['role'] = user['role']
        if user['role'] == 'admin': return redirect('/admin_dashboard')
        if user['role'] == 'doctor': return redirect('/doctor_dashboard')
        if user['role'] == 'receptionist': return redirect('/reception_dashboard')
    return "Login Failed. <a href='/login_page'>Try again</a>"

@app.route('/admin_dashboard')
def admin_dashboard():
    if not login_required('admin'): return redirect('/login_page')
    conn = get_db_connection()
    users = conn.execute('SELECT * FROM users').fetchall()
    appts = conn.execute('SELECT * FROM appointments').fetchall()
    conn.close()
    return render_template('admin_dashboard.html', users=users, appts=appts)

@app.route('/admin/create_user', methods=['POST'])
def create_user():
    if not login_required('admin'): return redirect('/')
    u, p, n, r = request.form['username'], request.form['password'], request.form['name'], request.form['role']
    ph, sp = request.form.get('phone', ''), request.form.get('spec', '')
    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO users (username, password, name, role, phone_number, specialization) VALUES (?,?,?,?,?,?)', (u,p,n,r,ph,sp))
        conn.commit()
    except: return "Error: Username exists."
    finally: conn.close()
    return redirect('/admin_dashboard')

@app.route('/admin/delete_user/<username>')
def delete_user(username):
    if not login_required('admin'): return redirect('/')
    conn = get_db_connection()
    conn.execute('DELETE FROM users WHERE username = ?', (username,))
    conn.commit()
    conn.close()
    return redirect('/admin_dashboard')

@app.route('/reception_dashboard')
def reception_dashboard():
    if not login_required('receptionist'): return redirect('/login_page')
    conn = get_db_connection()
    doctors = conn.execute('SELECT username, specialization FROM users WHERE role = "doctor"').fetchall()
    today = datetime.date.today().strftime('%Y-%m-%d')
    count = conn.execute('SELECT COUNT(*) FROM appointments WHERE appt_date = ?', (today,)).fetchone()[0]
    conn.close()
    return render_template('index.html', count=count, doctors=doctors)

@app.route('/doctor_dashboard')
def doctor_dashboard():
    if not login_required('doctor'): return redirect('/login_page')
    doc_id = session['user_id']
    conn = get_db_connection()
    doc = conn.execute('SELECT * FROM users WHERE username = ?', (doc_id,)).fetchone()
    today = datetime.date.today().strftime('%Y-%m-%d')
    t_count = conn.execute('SELECT COUNT(*) FROM appointments WHERE appt_date = ? AND assigned_doctor = ?', (today, doc_id)).fetchone()[0]
    appts = conn.execute('SELECT * FROM appointments WHERE assigned_doctor = ? ORDER BY appt_date ASC', (doc_id,)).fetchall()
    conn.close()
    return render_template('doctor_dashboard.html', doc=doc, today=t_count, total=len(appts), appts=appts)

@app.route('/view_records')
def view_records():
    if not login_required(): return redirect('/login_page')
    conn = get_db_connection()
    appointments = conn.execute('SELECT * FROM appointments ORDER BY appt_date ASC').fetchall()
    conn.close()
    return render_template('view.html', appointments=appointments)

@app.route('/book', methods=['POST'])
def book():
    if not (login_required('receptionist') or login_required('admin')): return "Unauthorized"
    name, phone, date, time_val, doc_id = request.form['name'], request.form['phone'], request.form['date'], request.form['time'], request.form['doctor_id']
    conn = get_db_connection()
    conn.execute('INSERT INTO appointments (patient_name, phone_number, appt_date, appt_time, assigned_doctor, reminder_sent) VALUES (?,?,?,?,?,0)', (name, phone, date, time_val, doc_id))
    conn.commit()
    doc = conn.execute('SELECT name, phone_number FROM users WHERE username = ?', (doc_id,)).fetchone()
    if doc:
        p_msg = f"Katondo Clinic: Hello {name}, your appointment with Dr. {doc['name']} is confirmed for {date} at {time_val}."
        d_msg = f"MedApp Alert: Dr. {doc['name']}, you have a new appointment with patient {name} on {date} at {time_val}."
        try:
            send_sms(phone, p_msg)
            if doc['phone_number']: send_sms(doc['phone_number'], d_msg)
        except: pass
    conn.close()
    return redirect('/view_records')

@app.route('/reschedule/<int:id>')
def reschedule(id):
    if not login_required(): return redirect('/login_page')
    conn = get_db_connection()
    appointment = conn.execute('SELECT * FROM appointments WHERE id = ?', (id,)).fetchone()
    doctors = conn.execute('SELECT username, specialization FROM users WHERE role = "doctor"').fetchall()
    conn.close()
    return render_template('reschedule.html', appointment=appointment, doctors=doctors)

@app.route('/update_appointment', methods=['POST'])
def update_appointment():
    if not login_required(): return "Unauthorized"
    appt_id, date, time_val, doc_id = request.form['id'], request.form['date'], request.form['time'], request.form['doctor_id']
    conn = get_db_connection()
    conn.execute('UPDATE appointments SET appt_date = ?, appt_time = ?, assigned_doctor = ?, reminder_sent = 0 WHERE id = ?', (date, time_val, doc_id, appt_id))
    conn.commit()
    conn.close()
    return redirect('/view_records')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)