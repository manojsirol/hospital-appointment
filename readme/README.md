# 🏥 Hospital Appointment Management System - Documentation

Welcome to the comprehensive documentation directory for the **Hospital Appointment Management System**.

---

## 📁 Documentation Index

This directory contains detailed technical documentation, setup guides, architectural specifications, and fix reports for the system:

1. **[Setup Guide](SETUP_GUIDE.md)**  
   Step-by-step instructions for environment configuration, installing dependencies, database setup, and running the application locally or in production.

2. **[Architecture Specification](ARCHITECTURE.md)**  
   Detailed breakdown of the Flask Blueprint architecture, application routes, security, state management, and database models.

3. **[Fix & Security Report](FIX_REPORT.md)**  
   Comprehensive report detailing resolved bugs, database migration, Supabase Row-Level Security (RLS) policies, and performance enhancements.

---

## 🚀 Quick Overview

The application features three isolated user interfaces:
- 👥 **Patient Portal (`/patient/`)**: Doctor browsing, slot selection, appointment booking, and instant confirmation.
- 👨‍⚕️ **Doctor Dashboard (`/doctor/`)**: Personal appointment schedules, patient details, appointment completion tracking, and stats.
- 🏥 **Admin Panel (`/admin/`)**: Complete system monitoring, doctor user management, slot generation, and analytical dashboards.

---

## 🔒 Security & Data Privacy

- Environment variable isolation via `.env` (excluded from version control).
- Database credentials and connection secrets stored safely in environment variables.
- Role-based route protection for admin and doctor endpoints.

---

*For full project source code and main entry points, refer back to the project root directory.*
