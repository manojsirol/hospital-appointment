"""Authentication routes"""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash, generate_password_hash
from models import fetch_one, insert_row

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Login page for doctors and admins"""
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        user = fetch_one('users', eq={'email': email})

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['role'] = user['role']

            if user['role'] == 'admin':
                flash(f'Welcome Admin {user["name"]}!', 'success')
                return redirect(url_for('admin.dashboard'))
            else:
                flash(f'Welcome Dr. {user["name"]}!', 'success')
                return redirect(url_for('doctor.schedule'))

        flash('Invalid email or password', 'error')

    return render_template('auth/login.html')


@auth_bp.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    flash('You have been logged out', 'success')
    return redirect(url_for('patient.home'))


@auth_bp.route('/setup')
def setup():
    """Setup admin account (run once)"""
    existing = fetch_one('users', eq={'email': 'admin@hospital.com'})
    if existing:
        return 'Admin already exists! Go to /auth/login — use admin@hospital.com / admin123'

    insert_row(
        'users',
        {
            'name': 'Admin',
            'email': 'admin@hospital.com',
            'password': generate_password_hash('admin123'),
            'role': 'admin',
        },
    )

    return 'SUCCESS! Admin created. Go to /auth/login — email: admin@hospital.com password: admin123'
