# 🚀 Hospital App - New Architecture Setup Guide

## What Changed?

Your hospital app has been **completely restructured** into a **multi-module Flask application** with three distinct interfaces:

### Before (Single app.py):
- Mixed routes for all users
- Shared templates with unclear separation
- Difficult to maintain and scale

### After (Blueprints Architecture):
```
📱 Patient Portal    → /patient/*  (Purple theme)
👨‍⚕️ Doctor Dashboard → /doctor/*  (Teal theme)  
🏥 Admin Panel       → /admin/*   (Red theme)
```

---

## Quick Start

### 1️⃣ **Install Dependencies**
```bash
python -m pip install -r requirements.txt
```

### 2️⃣ **Run the App**
- **Windows:** Double-click `START_APP.bat`
- **Command Line:** `python app.py`

### 3️⃣ **Access the Interfaces**

#### 👥 **Patient Interface**
- URL: `http://127.0.0.1:5000/patient`
- Browse doctors
- Book appointments
- No login required!

#### 👨‍⚕️ **Doctor Dashboard**
- URL: `http://127.0.0.1:5000/auth/login`
- Login with doctor credentials
- View appointments
- Mark appointments complete

#### 🏥 **Admin Panel**
- URL: `http://127.0.0.1:5000/auth/login`
- Login with: `admin@hospital.com` / `admin123`
- Manage doctors
- View all appointments
- System statistics

---

## File Structure

```
hospital-app/
│
├── 📄 app.py              # Main entry point (NEW)
├── 📄 config.py               # Configuration (NEW)
├── 📄 models.py               # Database functions (NEW)
├── 📄 requirements.txt
│
├── 📁 routes/                 # Blueprint modules (NEW)
│   ├── auth.py               # Login/logout
│   ├── patient.py            # Patient booking
│   ├── doctor.py             # Doctor dashboard
│   └── admin.py              # Admin management
│
├── 📁 templates/             # Reorganized (NEW)
│   ├── auth/
│   │   └── login.html
│   ├── patient/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── book.html
│   │   ├── slots.html
│   │   ├── payment.html
│   │   └── confirmation.html
│   ├── doctor/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   └── schedule.html
│   └── admin/
│       ├── base.html
│       ├── dashboard.html
│       ├── doctors.html
│       └── appointments.html
│
├── 📁 static/css/
│   └── style.css
│
└── 📄 hospital.db             # SQLite database (auto-created)
```

---

## User Flows

### 👥 **Patient Flow**
```
1. Visit /patient
2. Browse doctors by specialization
3. Click "Book" on a doctor
4. Enter: Name, Age, City
5. Select appointment slot
6. Review & Pay (simulated)
7. Get booking confirmation
```

### 👨‍⚕️ **Doctor Flow**
```
1. Go to /auth/login
2. Enter: Email (created by admin) + Password
3. View dashboard with stats
4. Go to schedule
5. See all appointments
6. Mark as completed
7. Track patient history
```

### 🏥 **Admin Flow**
```
1. Go to /auth/login
2. Enter: admin@hospital.com / admin123
3. View dashboard (stats & recent appointments)
4. Go to Doctors page
5. Add new doctor → slots auto-generated
6. View all appointments
7. Manage system
```

---

## Key Improvements

✅ **Modular Architecture**
- Each section (patient, doctor, admin) in separate files
- Easy to add features without affecting others

✅ **Clean Separation**
- Patient portal independent design
- Doctor dashboard with custom theme
- Admin panel with management tools

✅ **Better Maintenance**
- Code organized by feature (blueprints)
- Templates organized by role
- Configuration centralized

✅ **Scalability**
- Easy to add new features
- Can be deployed with multiple workers
- Database remains the same

---

## Important Routes

| Interface | Route | Purpose |
|-----------|-------|---------|
| Patient | `/patient/` | Browse doctors |
| Patient | `/patient/book` | Book appointment |
| Patient | `/patient/slots` | Select slot |
| Patient | `/patient/process_payment` | Complete booking |
| Doctor | `/doctor/schedule` | View appointments |
| Doctor | `/doctor/dashboard` | View stats |
| Admin | `/admin/dashboard` | Dashboard |
| Admin | `/admin/doctors` | Manage doctors |
| Admin | `/admin/appointments` | All appointments |
| Auth | `/auth/login` | Staff login |
| Auth | `/auth/logout` | Logout |
| Auth | `/auth/setup` | Create admin (once) |

---

## Configuration

Edit `config.py` to customize:
- Secret key for sessions
- Debug mode
- Database location

```python
# config.py
class Config:
    SECRET_KEY = 'your_secret_key'
    DATABASE = 'hospital.db'
    DEBUG = False
```

---

## Database

SQLite database with 5 tables:
1. **users** - Accounts (admin, doctors)
2. **doctors** - Doctor profiles
3. **patients** - Patient info
4. **slots** - Time slots
5. **appointments** - Bookings

**Auto-initialization:** Database & tables created on first run

---

## Common Tasks

### Add a Doctor (Admin)
1. Login at `/auth/login`
2. Go to Doctors page
3. Click "+ Add New Doctor"
4. Fill details
5. Slots auto-generated for 7 days

### Reset Admin Password
1. Delete `hospital.db`
2. Run `http://127.0.0.1:5000/auth/setup` again

### View All Appointments (Admin)
1. Go to `/admin/appointments`
2. See complete appointment history

---

## Troubleshooting

**Problem:** Port 5000 already in use
- Solution: Change port in `app.py` line: `app.run(debug=True, host='127.0.0.1', port=5001)`

**Problem:** Database errors
- Solution: Delete `hospital.db` and restart

**Problem:** Cannot login
- Solution: Ensure admin exists via `/auth/setup`

---

## Next Steps

1. ✅ Run the application
2. ✅ Test all three interfaces
3. ✅ Add doctors via admin panel
4. ✅ Book appointment as patient
5. ✅ View schedule as doctor

---

## Support Files

- `README_RESTRUCTURED.md` - Full architecture documentation
- `app.py` - Main application file
- `config.py` - Configuration settings
- `models.py` - Database utilities

---

**Ready to run!** 🚀

Start with: `python app.py`

Access: `http://127.0.0.1:5000/patient`
