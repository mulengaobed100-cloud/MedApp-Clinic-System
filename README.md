# MedApp Clinic Appointment System

A 3-Tier medical clinic appointment system prototype designed for secure appointment scheduling and automated SMS confirmations.

## 🚀 Tech Stack
* **Frontend:** HTML5, CSS3, Bootstrap
* **Backend:** Python (Flask Web Framework)
* **Database:** SQLite (Relational DB)
* **Notifications:** Textbae SMS API Gateway

## 📂 System Architecture & Deliverables
This prototype follows a classic **3-Tier Architecture**:
1. **Presentation Layer:** User dashboard, login page, and appointment booking forms.
2. **Application Layer:** Authentication, slot validation, database writing, and SMS dispatching.
3. **Database Layer:** SQLite databases storing tables for Users, Patients, and Appointments.

## 🛠️ Local Installation & Setup
To run this prototype locally on your machine:

1. Clone or download this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
Run the application:

Bash
python app.py
Access the web interface in your browser at http://127.0.0.1:5000/.

🔑 Demo Test Credentials
Use the following accounts to test the system:

Administrator: admin@medapp.com / Password: adminpassword

Receptionist: receptionist@medapp.com / Password: receptionistpassword

Doctor: doctor@medapp.com / Password: doctorpassword
