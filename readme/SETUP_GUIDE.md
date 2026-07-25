# 🚀 Hospital App - Setup & Deployment Guide

This guide provides step-by-step instructions to set up, configure, run, and deploy the Hospital Appointment Management System.

---

## 🛠️ Requirements

- **Python**: 3.9 or higher
- **Package Manager**: `pip`
- **Database**: SQLite3 (built-in) or Supabase PostgreSQL (optional cloud database)

---

## 📥 Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/manojsirol/hospital-appointment.git
   cd hospital-appointment
   ```

2. **Create & Activate Virtual Environment**
   ```bash
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # Linux/macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## ⚙️ Environment Configuration

Create a `.env` file in the root directory (do **NOT** commit this file):

```env
SECRET_KEY=your_secure_random_secret_key
DATABASE_URL=sqlite:///hospital.db
# Optional Supabase integration:
# SUPABASE_URL=https://your-project.supabase.co
# SUPABASE_KEY=your-supabase-anon-key
```

---

## 🏃 Running the Application

### Option A: Standard Execution
```bash
python app.py
```

### Option B: Windows Batch Script
Double-click `START_APP.bat` or run:
```cmd
START_APP.bat
```

The application will start locally at: `http://127.0.0.1:5000`

---

## 🔑 Initial Admin Setup

On first startup, initialize the default administrator account by navigating to:
```
http://127.0.0.1:5000/auth/setup
```

**Default Credentials:**
- **Email:** `admin@hospital.com`
- **Password:** `admin123` *(Change immediately after first login)*

---

## 🏥 Interface Routes

| Role | Base URL | Description |
|------|----------|-------------|
| 👥 **Patient** | `/patient/` | Doctor search, slot booking, payment simulation |
| 👨‍⚕️ **Doctor** | `/doctor/schedule` | Manage schedule and complete appointments |
| 🏥 **Admin** | `/admin/dashboard` | Manage doctors, slots, and system overview |
| 🔑 **Auth** | `/auth/login` | Portal authentication for staff |
