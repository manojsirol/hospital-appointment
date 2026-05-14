"""Doctor dashboard routes"""
from flask import Blueprint, render_template, redirect, url_for, session, flash, request
from functools import wraps
from datetime import date
from models import fetch_all, fetch_one, fetch_by_ids, update_row

doctor_bp = Blueprint('doctor', __name__, url_prefix='/doctor')


def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


def doctor_required(f):
    """Decorator to require doctor role"""
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get('role') != 'doctor':
            flash('Doctor access required', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated


def _attach_appointment_data(appointments):
    patient_ids = {appointment['patient_id'] for appointment in appointments}
    slot_ids = {appointment['slot_id'] for appointment in appointments}

    patients = fetch_by_ids('patients', list(patient_ids))
    slots = fetch_by_ids('slots', list(slot_ids))

    patient_map = {patient['id']: patient for patient in patients}
    slot_map = {slot['id']: slot for slot in slots}

    for appointment in appointments:
        patient = patient_map.get(appointment['patient_id'], {})
        slot = slot_map.get(appointment['slot_id'], {})

        appointment['patient_name'] = patient.get('name')
        appointment['patient_age'] = patient.get('age')
        appointment['patient_city'] = patient.get('city')
        appointment['slot_date'] = slot.get('slot_date')
        appointment['slot_time'] = slot.get('slot_time')

    return appointments


@doctor_bp.route('/schedule')
@login_required
@doctor_required
def schedule():
    """Doctor view their schedule — only active (confirmed) appointments"""
    doctor = fetch_one('doctors', eq={'user_id': session['user_id']})

    if not doctor:
        flash('Doctor profile not found', 'error')
        return redirect(url_for('auth.login'))

    all_appointments = fetch_all('appointments', eq={'doctor_id': doctor['id']})
    all_appointments = _attach_appointment_data(all_appointments)

    # Split into active (confirmed) and closed (completed/cancelled)
    active_appointments = [a for a in all_appointments if a.get('status') == 'confirmed']
    active_appointments.sort(key=lambda item: (item.get('slot_date') or '', item.get('slot_time') or ''))

    total_completed = sum(1 for a in all_appointments if a.get('status') == 'completed')
    total_confirmed = len(active_appointments)

    return render_template(
        'doctor/schedule.html',
        doctor=doctor,
        appointments=active_appointments,
        total_completed=total_completed,
        total_confirmed=total_confirmed,
        total_all=len(all_appointments),
    )


@doctor_bp.route('/closed')
@login_required
@doctor_required
def closed():
    """Doctor view closed (completed) appointments"""
    doctor = fetch_one('doctors', eq={'user_id': session['user_id']})

    if not doctor:
        flash('Doctor profile not found', 'error')
        return redirect(url_for('auth.login'))

    all_appointments = fetch_all('appointments', eq={'doctor_id': doctor['id']})
    all_appointments = _attach_appointment_data(all_appointments)

    closed_appointments = [a for a in all_appointments if a.get('status') in ('completed', 'cancelled')]
    closed_appointments.sort(key=lambda item: (item.get('slot_date') or '', item.get('slot_time') or ''), reverse=True)

    total_revenue = sum(a.get('amount_paid', 0) for a in closed_appointments if a.get('status') == 'completed')

    return render_template(
        'doctor/closed.html',
        doctor=doctor,
        appointments=closed_appointments,
        total_revenue=total_revenue,
    )


@doctor_bp.route('/update_status/<appointment_id>', methods=['POST'])
@login_required
@doctor_required
def update_status(appointment_id):
    """Allow a doctor to change the status of their own appointment"""
    doctor = fetch_one('doctors', eq={'user_id': session['user_id']})

    if not doctor:
        flash('Doctor profile not found', 'error')
        return redirect(url_for('auth.login'))

    appointment = fetch_one('appointments', eq={'id': appointment_id})

    if not appointment:
        flash('Appointment not found.', 'error')
        return redirect(url_for('doctor.schedule'))

    # Only the assigned doctor can change the status
    if appointment['doctor_id'] != doctor['id']:
        flash('You can only manage your own appointments.', 'error')
        return redirect(url_for('doctor.schedule'))

    new_status = request.form.get('status', '')

    if new_status not in ('completed', 'cancelled'):
        flash('Invalid status.', 'error')
        return redirect(url_for('doctor.schedule'))

    update_row('appointments', {'status': new_status}, eq={'id': appointment_id})

    if new_status == 'completed':
        flash(f'Appointment marked as completed.', 'success')
    else:
        flash(f'Appointment has been cancelled.', 'success')

    return redirect(url_for('doctor.schedule'))


@doctor_bp.route('/availability', methods=['POST'])
@login_required
@doctor_required
def toggle_availability():
    """Toggle availability status for the doctor"""
    doctor = fetch_one('doctors', eq={'user_id': session['user_id']})
    if not doctor:
        flash('Doctor profile not found', 'error')
        return redirect(url_for('auth.login'))

    # is_available is boolean in Supabase
    new_status = not doctor.get('is_available', True)
    update_row('doctors', {'is_available': new_status}, eq={'id': doctor['id']})

    if new_status:
        flash('Your profile is now available for new bookings.', 'success')
    else:
        flash('Your profile is now unavailable for new bookings.', 'success')
    return redirect(url_for('doctor.schedule'))


@doctor_bp.route('/dashboard')
@login_required
@doctor_required
def dashboard():
    """Doctor dashboard with stats"""
    doctor = fetch_one('doctors', eq={'user_id': session['user_id']})

    if not doctor:
        flash('Doctor profile not found', 'error')
        return redirect(url_for('auth.login'))

    appointments = fetch_all('appointments', eq={'doctor_id': doctor['id']})
    upcoming_slots = fetch_by_ids('slots', [appointment['slot_id'] for appointment in appointments])
    slot_map = {slot['id']: slot for slot in upcoming_slots}

    total_appointments = len(appointments)
    total_patients = len({appointment['patient_id'] for appointment in appointments})
    upcoming_appointments = sum(
        1
        for appointment in appointments
        if appointment.get('status') == 'confirmed'
        and slot_map.get(appointment['slot_id'], {}).get('slot_date', '') >= date.today().isoformat()
    )
    total_revenue = sum(a.get('amount_paid', 0) for a in appointments if a.get('status') == 'completed')

    return render_template(
        'doctor/dashboard.html',
        doctor=doctor,
        total_appointments=total_appointments,
        total_patients=total_patients,
        upcoming_appointments=upcoming_appointments,
        total_revenue=total_revenue,
    )
