"""Patient booking routes"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from datetime import date
from models import fetch_all, fetch_one, insert_row, update_row, generate_booking_id, generate_slots_for_doctor

patient_bp = Blueprint('patient', __name__, url_prefix='/patient')


@patient_bp.route('/')
def home():
    """Patient home - browse doctors"""
    doctors = fetch_all('doctors', order=[('specialization', False), ('name', False)])
    specializations = sorted({d['specialization'] for d in doctors})
    return render_template('patient/home.html', doctors=doctors, specializations=specializations)


@patient_bp.route('/book', methods=['GET', 'POST'])
def book():
    """Patient book appointment"""
    specialization_filter = request.args.get('specialization', '')
    doctor_id = request.args.get('doctor_id', '')

    if specialization_filter:
        doctors = fetch_all('doctors', eq={'specialization': specialization_filter}, order=[('name', False)])
    else:
        doctors = fetch_all('doctors', order=[('specialization', False), ('name', False)])

    specializations = sorted({d['specialization'] for d in doctors})

    if request.method == 'POST':
        selected_doctor = request.form.get('doctor_id')

        if not selected_doctor:
            flash('Please select a doctor to continue', 'error')
            return redirect(url_for('patient.book'))

        # UUIDs are strings — no int() cast
        doctor = fetch_one('doctors', eq={'id': selected_doctor})
        if not doctor or not doctor.get('is_available', True):
            flash('This doctor is currently unavailable. Please choose another.', 'error')
            return redirect(url_for('patient.book'))

        session['booking_form'] = {
            'name': request.form.get('name', '').strip(),
            'age': request.form.get('age', '').strip(),
            'city': request.form.get('city', '').strip(),
            'doctor_id': selected_doctor
        }

        return redirect(url_for('patient.slots'))

    return render_template('patient/book.html', doctors=doctors, specializations=specializations,
                           selected_doctor=doctor_id, selected_specialization=specialization_filter)


@patient_bp.route('/slots')
def slots():
    """Patient select slot"""
    form = session.get('booking_form')

    if not form:
        return redirect(url_for('patient.book'))

    doctor = fetch_one('doctors', eq={'id': form['doctor_id']})

    if not doctor:
        flash('Selected doctor was not found', 'error')
        return redirect(url_for('patient.book'))

    if not doctor.get('is_available', True):
        flash('This doctor is currently unavailable. Please choose another.', 'error')
        return redirect(url_for('patient.book'))

    # is_booked is a boolean in Supabase
    free_slots = fetch_all(
        'slots',
        eq={'doctor_id': doctor['id'], 'is_booked': False},
        gte={'slot_date': date.today().isoformat()},
        order=[('slot_date', False), ('slot_time', False)]
    )

    if not free_slots:
        generate_slots_for_doctor(doctor['id'], doctor)
        free_slots = fetch_all(
            'slots',
            eq={'doctor_id': doctor['id'], 'is_booked': False},
            gte={'slot_date': date.today().isoformat()},
            order=[('slot_date', False), ('slot_time', False)]
        )

    return render_template('patient/slots.html', slots=free_slots, doctor=doctor, form=form)


@patient_bp.route('/confirm_slot', methods=['POST'])
def confirm_slot():
    """Patient confirm slot and proceed to payment"""
    slot_id = request.form.get('slot_id')

    if not slot_id:
        flash('Please select a slot to continue', 'error')
        return redirect(url_for('patient.slots'))

    # UUIDs are strings — no int() cast
    slot = fetch_one('slots', eq={'id': slot_id})

    if not slot or slot.get('is_booked'):
        flash('The selected slot is unavailable. Please choose another.', 'error')
        return redirect(url_for('patient.slots'))

    doctor = fetch_one('doctors', eq={'id': slot['doctor_id']})
    session['selected_slot'] = slot_id

    return render_template('patient/payment.html', slot=slot, doctor=doctor, form=session.get('booking_form'))


@patient_bp.route('/process_payment', methods=['POST'])
def process_payment():
    """Process patient payment and confirm appointment"""
    form = session.get('booking_form')
    slot_id = session.get('selected_slot')

    if not form or not slot_id:
        return redirect(url_for('patient.book'))

    slot = fetch_one('slots', eq={'id': slot_id})

    if not slot or slot.get('is_booked'):
        flash('Sorry, this slot was already booked. Please choose another.', 'error')
        return redirect(url_for('patient.slots'))

    patient = insert_row(
        'patients',
        {'name': form['name'], 'age': int(form['age']), 'city': form['city']}
    )

    booking_id = generate_booking_id()
    doctor = fetch_one('doctors', eq={'id': slot['doctor_id']})

    insert_row(
        'appointments',
        {
            'booking_id': booking_id,
            'patient_id': patient['id'],
            'doctor_id': doctor['id'],
            'slot_id': slot['id'],
            'status': 'confirmed',
            'payment_status': 'paid',
            'amount_paid': doctor['fee']
        }
    )

    # is_booked is boolean in Supabase
    update_row('slots', {'is_booked': True}, eq={'id': slot['id']})

    session.pop('booking_form', None)
    session.pop('selected_slot', None)

    patient = fetch_one('patients', eq={'id': patient['id']})

    return render_template('patient/confirmation.html', booking_id=booking_id, patient=patient,
                           doctor=doctor, slot=slot)
