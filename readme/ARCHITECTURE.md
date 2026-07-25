# 🏗️ Architecture Specification

The Hospital Appointment Management System is designed as a modular, Blueprint-based Flask application enforcing clean separation of concerns across presentation, routing, business logic, and persistence.

---

## 📐 System Layout

```
hospital-appointment/
├── app.py                  # Main Flask Application Entry Point
├── config.py               # Central Environment & App Configuration
├── models.py               # Data Abstraction & Database Helpers
├── requirements.txt        # Python Dependencies
├── .gitignore              # Ignored Files & Secrets
│
├── readme/                 # System Documentation Folder
│   ├── README.md           # Documentation Overview
│   ├── SETUP_GUIDE.md      # Installation & Configuration Guide
│   ├── ARCHITECTURE.md     # System Architecture Specification
│   └── FIX_REPORT.md        # Maintenance & Security Audit Report
│
├── routes/                 # Flask Blueprints
│   ├── auth.py             # Staff Authentication & Session Control
│   ├── patient.py          # Public Patient Booking Flow
│   ├── doctor.py           # Doctor Portal & Schedule Management
│   └── admin.py            # System Administration & Doctor Onboarding
│
├── templates/              # Jinja2 HTML Views
│   ├── admin/              # Admin Views
│   ├── auth/               # Auth Views
│   ├── doctor/             # Doctor Views
│   └── patient/            # Patient Views
│
└── static/                 # Static Assets
    └── css/                # Application Stylesheets
```

---

## 🔌 Blueprint Modules

### 1. `auth` Blueprint (`/auth`)
- Manages authentication sessions (`session['user_id']`, `session['role']`).
- Password hashing and verification.
- Admin bootstrap initialization.

### 2. `patient` Blueprint (`/patient`)
- Public interface requiring no authentication.
- Real-time slot availability checking.
- Atomic appointment booking transactions.

### 3. `doctor` Blueprint (`/doctor`)
- Role-protected endpoints requiring `role == 'doctor'`.
- Interactive schedule view and appointment status mutation.

### 4. `admin` Blueprint (`/admin`)
- Role-protected endpoints requiring `role == 'admin'`.
- Doctor profile creation with automated slot generation.
- Full system appointment overview and metrics.

---

## 🗄️ Database Schema

The relational schema consists of 5 core entities:
1. **`users`**: Admin and Doctor credentials (`id`, `name`, `email`, `password_hash`, `role`, `created_at`).
2. **`doctors`**: Extended doctor details (`id`, `user_id`, `specialization`, `phone`, `room_number`).
3. **`patients`**: Patient info (`id`, `name`, `age`, `city`, `phone`).
4. **`slots`**: Time slots for appointments (`id`, `doctor_id`, `slot_date`, `slot_time`, `is_booked`).
5. **`appointments`**: Bookings (`id`, `patient_id`, `doctor_id`, `slot_id`, `booking_date`, `status`, `reference_code`).
