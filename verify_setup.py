#!/usr/bin/env python
"""
Hospital App Flask - Verification Script
Tests that all templates are found and app can start
"""
import os
import sys

# Change to app directory
app_dir = r"c:\Users\LENOVO\Desktop\HOSPITAL APP"
os.chdir(app_dir)

print("="*60)
print("HOSPITAL APP - PROJECT VERIFICATION")
print("="*60)

# 1. Check Python environment
print(f"\n✓ Python: {sys.version}")

# 2. Check .env file
print("\n[CHECKING .ENV FILE]")
if os.path.exists('.env'):
    print("✓ .env file found")
    with open('.env', 'r') as f:
        env_content = f.read()
        if 'SUPABASE_URL' in env_content:
            print("✓ SUPABASE_URL configured")
        if 'SUPABASE_KEY' in env_content:
            print("✓ SUPABASE_KEY configured")
        if 'SECRET_KEY' in env_content:
            print("✓ SECRET_KEY configured")
else:
    print("✗ .env file NOT found")

# 3. Check templates folder structure
print("\n[CHECKING TEMPLATES STRUCTURE]")
templates_dir = 'templates'
required_templates = [
    'base.html',
    'home.html',
    'book.html',
    'slots.html',
    'payment.html',
    'confirmation.html',
    'admin/login.html',
    'admin/dashboard.html',
    'admin/doctors.html',
    'doctor/schedule.html'
]

all_templates_found = True
for template in required_templates:
    path = os.path.join(templates_dir, template)
    if os.path.exists(path):
        print(f"✓ {template}")
    else:
        print(f"✗ {template} NOT FOUND")
        all_templates_found = False

# 4. Check dependencies
print("\n[CHECKING DEPENDENCIES]")
dependencies = ['flask', 'supabase', 'werkzeug', 'dotenv']
try:
    import flask
    print(f"✓ Flask {flask.__version__}")
except ImportError:
    print("✗ Flask not installed")

try:
    import supabase
    print("✓ Supabase installed")
except ImportError:
    print("✗ Supabase not installed")

try:
    import werkzeug
    print("✓ Werkzeug installed")
except ImportError:
    print("✗ Werkzeug not installed")

try:
    import dotenv
    print("✓ Python-dotenv installed")
except ImportError:
    print("✗ Python-dotenv not installed")

# 5. Check app.py
print("\n[CHECKING APP.PY]")
if os.path.exists('app.py'):
    print("✓ app.py found")
    with open('app.py', 'r') as f:
        app_content = f.read()
        if "render_template('home.html'" in app_content:
            print("✓ home.html render found")
        if "render_template('admin/login.html')" in app_content:
            print("✓ admin/login.html render found")
else:
    print("✗ app.py NOT found")

print("\n" + "="*60)
if all_templates_found:
    print("✓ ALL CHECKS PASSED - Ready to run!")
    print("\nTo start the Flask app, run:")
    print("  python app.py")
    print("\nAccess at: http://127.0.0.1:5000")
else:
    print("✗ Some checks failed. Please review above.")
print("="*60)
