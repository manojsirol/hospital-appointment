# 🏥 Hospital Appointment Management System

A full-stack, modular Flask application for managing hospital doctor appointments, patient bookings, and administrative tasks.

---

## 📚 Documentation Index

All detailed technical documentation is organized in the [`readme/`](readme/) directory:

- 📁 **[`readme/`](readme/) Directory**
  - 🚀 **[Setup Guide](readme/SETUP_GUIDE.md)**: Environment setup, dependency installation, and running the app.
  - 🏗️ **[Architecture Specification](readme/ARCHITECTURE.md)**: Blueprint breakdown, database schemas, and application design.
  - 🛡️ **[Security & Audit Report](readme/FIX_REPORT.md)**: Security policies, environment variable isolation, and bug fixes.
  - 📖 **[Documentation Overview](readme/README.md)**: Overview of all technical documentation.

---

## ⚡ Quick Start

```bash
# 1. Install dependencies
python -m pip install -r requirements.txt

# 2. Start the application
python app.py
# Or on Windows: double-click START_APP.bat
```

Access the application in your browser:
- 👥 **Patient Portal**: [http://127.0.0.1:5000/patient](http://127.0.0.1:5000/patient)
- 🔑 **Staff / Admin Login**: [http://127.0.0.1:5000/auth/login](http://127.0.0.1:5000/auth/login)
- ⚙️ **Admin Setup (First Run)**: [http://127.0.0.1:5000/auth/setup](http://127.0.0.1:5000/auth/setup)

---

## 🎯 Features & Portals

### 👥 1. Patient Portal (`/patient/*`)
- Browse doctors filtered by medical specialization.
- View available appointment time slots in real time.
- Complete slot bookings with instant confirmation reference codes.

### 👨‍⚕️ 2. Doctor Dashboard (`/doctor/*`)
- Secure login for medical staff.
- View daily schedule and patient booking details.
- Mark appointments as completed.

### 🏥 3. Admin Panel (`/admin/*`)
- Manage doctors (add/edit profiles with auto-generated slots).
- Monitor system-wide appointment statistics.
- Complete system overview and metrics.

---

## 🛠️ Tech Stack

- **Backend**: Python 3, Flask (Blueprints architecture)
- **Database**: SQLite3 / Supabase PostgreSQL
- **Frontend**: HTML5, CSS3, Jinja2 Templates
- **Security**: Environment variable isolation, Session-based Auth, Row-Level Security (RLS)

---

## 🔒 Security & Safety

- Secrets and private API keys are kept isolated in `.env` and excluded from Git version control via `.gitignore`.
- Database files (`hospital.db`), virtual environment (`venv/`), `.vscode`, and `scratch/` are strictly ignored.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
