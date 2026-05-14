# 🏥 Hospital Appointment System - Restructured

## Project Structure

The application has been completely restructured with **three separate interfaces**:

### 1. 👥 **Patient Portal** (`/patient/*`)
- Browse available doctors by specialization
- Book appointments with real-time slot availability
- Make payments (simulated demo)
- Get booking confirmations

**Routes:**
- `/patient/` - Browse doctors
- `/patient/book` - Book appointment
- `/patient/slots` - Select slot
- `/patient/process_payment` - Complete booking

---

### 2. 👨‍⚕️ **Doctor Dashboard** (`/doctor/*`)
- View personal appointment schedule
- See patient details and appointment status
- Mark appointments as completed
- View statistics

**Routes:**
- `/doctor/schedule` - View appointments
- `/doctor/dashboard` - View stats
- `/doctor/complete/<id>` - Mark appointment complete

**Login:** Doctors login with email/password (created by admin)

---

### 3. 🏥 **Admin Panel** (`/admin/*`)
- Manage all doctors (add/edit)
- View system statistics
- Monitor all appointments
- Generate appointment slots automatically

**Routes:**
- `/admin/dashboard` - Main dashboard
- `/admin/doctors` - Manage doctors
- `/admin/add_doctor` - Add new doctor
- `/admin/appointments` - View all appointments

**Login Credentials:**
- Email: `admin@hospital.com`
- Password: `admin123`

---

## How to Run

### 1. **Install Dependencies**
```bash
python -m pip install -r requirements.txt
```

### 2. **Start the Application**
Using the batch file (Windows):
```bash
START_APP.bat
```

Or manually:
```bash
python app.py
```

### 3. **Access the Application**
- **Patient Portal:** http://127.0.0.1:5000/patient
- **Staff Login:** http://127.0.0.1:5000/auth/login
- **Setup Admin:** http://127.0.0.1:5000/auth/setup (run once)

---

## Project Architecture

```
hospital-app/
├── app.py              # Main application file with blueprints
├── config.py               # Configuration settings
├── models.py               # Database utilities & functions
├── requirements.txt        # Python dependencies
│
├── routes/                 # Flask blueprints
│   ├── auth.py            # Login/Logout
│   ├── patient.py         # Patient booking
│   ├── doctor.py          # Doctor dashboard
│   └── admin.py           # Admin panel
│
├── templates/             # HTML templates
│   ├── auth/
│   │   └── login.html     # Staff login page
│   ├── patient/           # Patient interface
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── book.html
│   │   ├── slots.html
│   │   ├── payment.html
│   │   └── confirmation.html
│   ├── doctor/            # Doctor interface
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   └── schedule.html
│   └── admin/             # Admin interface
│       ├── base.html
│       ├── dashboard.html
│       ├── doctors.html
│       └── appointments.html
│
├── static/
│   └── css/
│       └── style.css
│
└── hospital.db            # SQLite database (auto-created)
```

---

## Key Features

### ✨ **Patient Interface**
- Modern, clean design with gradient styling
- Filter doctors by specialization
- Real-time slot selection
- Payment simulation
- Booking confirmation with reference ID

### ✨ **Doctor Interface**
- Custom dashboard with teal gradient
- View all upcoming appointments
- Mark appointments as completed
- See appointment statistics

### ✨ **Admin Interface**
- Red theme for authority/management
- Add and manage doctors
- View system-wide statistics
- Monitor all appointments
- Auto-generate appointment slots

---

## Database Schema

### Tables:
1. **users** - Admin and Doctor accounts
2. **doctors** - Doctor profiles and details
3. **patients** - Patient information
4. **slots** - Appointment time slots
5. **appointments** - Appointment bookings

---

## Default Admin Setup

On first run, visit: `http://127.0.0.1:5000/auth/setup`

This creates:
- Email: `admin@hospital.com`
- Password: `admin123`

---

## Color Schemes

- **Patient Portal:** Purple/Violet gradient
- **Doctor Dashboard:** Teal/Cyan gradient  
- **Admin Panel:** Red gradient

Each interface has its own distinct visual identity!

---

## Technologies Used

- **Framework:** Flask (Python)
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3
- **Server:** Flask development server

---

## Future Enhancements

- [ ] Real payment gateway integration
- [ ] Email notifications
- [ ] SMS reminders
- [ ] Doctor review & ratings
- [ ] Appointment rescheduling
- [ ] Patient history & medical records
- [ ] Analytics & reporting
- [ ] Mobile app

---

## Support

For issues or questions, check the logs or contact the administrator.

**Last Updated:** May 2026
