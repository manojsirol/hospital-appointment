"""
Hospital Appointment System - Flask Application
Multi-interface application for patients, doctors, and admins
"""
from flask import Flask
from config import DevelopmentConfig
from models import init_db, close_db

# Import blueprints
from routes.auth import auth_bp
from routes.patient import patient_bp
from routes.doctor import doctor_bp
from routes.admin import admin_bp

# Create Flask app
app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

# Register database teardown
app.teardown_appcontext(close_db)

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(patient_bp)
app.register_blueprint(doctor_bp)
app.register_blueprint(admin_bp)


@app.route('/')
def index():
    """Redirect to patient home"""
    from flask import redirect, url_for
    return redirect(url_for('patient.home'))


@app.before_request
def before_request():
    """Ensure database tables exist before each request."""
    init_db()


if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='127.0.0.1', port=5000)
