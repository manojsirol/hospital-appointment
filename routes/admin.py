"""Admin panel routes"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from functools import wraps
from werkzeug.security import generate_password_hash
from models import (
    fetch_all,
    fetch_one,
    fetch_by_ids,
    insert_row,
    update_row,
    count_rows,
    generate_slots_for_doctor,
)

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    """Decorator to require admin role"""
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get('role') != 'admin':
            flash('Admin access required', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


def _attach_appointment_details(appointments):
    patient_ids = {appointment['patient_id'] for appointment in appointments}
    doctor_ids = {appointment['doctor_id'] for appointment in appointments}
    slot_ids = {appointment['slot_id'] for appointment in appointments}

    patients = fetch_by_ids('patients', list(patient_ids))
    doctors = fetch_by_ids('doctors', list(doctor_ids))
    slots = fetch_by_ids('slots', list(slot_ids))

    patient_map = {patient['id']: patient for patient in patients}
    doctor_map = {doctor['id']: doctor for doctor in doctors}
    slot_map = {slot['id']: slot for slot in slots}

    for appointment in appointments:
        appointment['patient_name'] = patient_map.get(appointment['patient_id'], {}).get('name')
        appointment['doctor_name'] = doctor_map.get(appointment['doctor_id'], {}).get('name')
        slot = slot_map.get(appointment['slot_id'], {})
        appointment['slot_date'] = slot.get('slot_date')
        appointment['slot_time'] = slot.get('slot_time')

    return appointments


@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Admin dashboard with statistics"""
    total_appointments = count_rows('appointments')
    total_doctors = count_rows('doctors')
    total_patients = count_rows('patients')

    all_appointments = fetch_all('appointments', order=[('created_at', True)])
    all_appointments = _attach_appointment_details(all_appointments)

    return render_template(
        'admin/dashboard.html',
        total_appointments=total_appointments,
        total_doctors=total_doctors,
        total_patients=total_patients,
        all_appointments=all_appointments,
    )


@admin_bp.route('/doctors')
@login_required
@admin_required
def doctors():
    """Manage doctors"""
    doctors_list = fetch_all('doctors', order=[('name', False)])
    user_ids = {doctor['user_id'] for doctor in doctors_list}
    users = fetch_by_ids('users', list(user_ids), select='id,email')
    user_map = {user['id']: user for user in users}

    appointments = fetch_all('appointments')
    appointment_counts = {}
    for appointment in appointments:
        appointment_counts[appointment['doctor_id']] = appointment_counts.get(appointment['doctor_id'], 0) + 1

    for doctor in doctors_list:
        doctor['doctor_email'] = user_map.get(doctor['user_id'], {}).get('email')
        doctor['total_appointments'] = appointment_counts.get(doctor['id'], 0)

    return render_template('admin/doctors.html', doctors=doctors_list)


@admin_bp.route('/add_doctor', methods=['POST'])
@login_required
@admin_required
def add_doctor():
    """Add new doctor"""
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip().lower()
    password = request.form.get('password', '')
    specialization = request.form.get('specialization', '').strip()
    fee = int(request.form.get('fee', 0))
    max_patients = int(request.form.get('max_patients', 0))
    slot_duration = int(request.form.get('slot_duration', 30))
    start_time = request.form.get('start_time', '09:00')
    end_time = request.form.get('end_time', '17:00')

    if not name or not email or not password or not specialization:
        flash('Please fill in all required fields', 'error')
        return redirect(url_for('admin.doctors'))

    try:
        user = insert_row(
            'users',
            {
                'name': name,
                'email': email,
                'password': generate_password_hash(password),
                'role': 'doctor',
            },
            returning='id',
        )

        doctor = insert_row(
            'doctors',
            {
                'user_id': user['id'],
                'name': name,
                'specialization': specialization,
                'fee': fee,
                'max_patients_per_day': max_patients,
                'slot_duration_mins': slot_duration,
                'start_time': start_time,
                'end_time': end_time,
                'is_available': True,
            },
            returning='id',
        )

        new_doctor = fetch_one('doctors', eq={'id': doctor['id']})
        generate_slots_for_doctor(doctor['id'], new_doctor)

        flash('Doctor added and slots generated for the next 7 days!', 'success')
    except Exception as e:
        flash(f'Error adding doctor: {str(e)}', 'error')

    return redirect(url_for('admin.doctors'))


# doctor_id is a UUID string from the URL
@admin_bp.route('/update_doctor/<doctor_id>', methods=['POST'])
@login_required
@admin_required
def update_doctor(doctor_id):
    """Update doctor details and availability"""
    specialization = request.form.get('specialization', '').strip()
    fee = int(request.form.get('fee', 0))
    max_patients = int(request.form.get('max_patients', 0))
    slot_duration = int(request.form.get('slot_duration', 30))
    start_time = request.form.get('start_time', '09:00')
    end_time = request.form.get('end_time', '17:00')
    is_available = request.form.get('is_available') == '1'

    update_row(
        'doctors',
        {
            'specialization': specialization,
            'fee': fee,
            'max_patients_per_day': max_patients,
            'slot_duration_mins': slot_duration,
            'start_time': start_time,
            'end_time': end_time,
            'is_available': is_available,
        },
        eq={'id': doctor_id},
    )

    doctor = fetch_one('doctors', eq={'id': doctor_id})
    generate_slots_for_doctor(doctor_id, doctor)

    flash('Doctor updated and slots regenerated!', 'success')
    return redirect(url_for('admin.doctors'))


@admin_bp.route('/regenerate_slots/<doctor_id>', methods=['POST'])
@login_required
@admin_required
def regenerate_slots(doctor_id):
    """Regenerate time slots for the selected doctor"""
    doctor = fetch_one('doctors', eq={'id': doctor_id})
    if doctor:
        generate_slots_for_doctor(doctor_id, doctor)
        flash('Time slots regenerated for the doctor.', 'success')
    else:
        flash('Doctor not found.', 'error')
    return redirect(url_for('admin.doctors'))


@admin_bp.route('/appointments')
@login_required
@admin_required
def appointments():
    """View all appointments — split into active and closed"""
    appointments_list = fetch_all('appointments', order=[('created_at', True)])
    appointments_list = _attach_appointment_details(appointments_list)

    active = [a for a in appointments_list if a.get('status') == 'confirmed']
    closed = [a for a in appointments_list if a.get('status') in ('completed', 'cancelled')]

    active.sort(key=lambda item: (item.get('slot_date') or '', item.get('slot_time') or ''))
    closed.sort(key=lambda item: (item.get('slot_date') or '', item.get('slot_time') or ''), reverse=True)

    total_revenue = sum(a.get('amount_paid', 0) for a in closed if a.get('status') == 'completed')

    return render_template(
        'admin/appointments.html',
        active_appointments=active,
        closed_appointments=closed,
        total_revenue=total_revenue,
    )
