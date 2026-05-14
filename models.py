"""Supabase-backed database access for Hospital App."""
import os
import random
from datetime import datetime, date, timedelta

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError('SUPABASE_URL and SUPABASE_KEY must be set in .env')

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def init_db():
    """No local SQLite database is required when using Supabase."""
    return


def close_db(exc=None):
    """No local database connection to close."""
    return


def _apply_filters(builder, eq=None, gte=None, lte=None, neq=None, in_=None):
    if eq:
        builder = builder.match(eq)
    if gte:
        for key, value in gte.items():
            builder = builder.gte(key, value)
    if lte:
        for key, value in lte.items():
            builder = builder.lte(key, value)
    if neq:
        for key, value in neq.items():
            builder = builder.neq(key, value)
    if in_:
        for key, values in in_.items():
            if values:
                builder = builder.in_(key, values)
    return builder


def _apply_order(builder, order):
    if not order:
        return builder
    order_items = order
    if isinstance(order, tuple) and len(order) == 2 and not isinstance(order[0], (list, tuple)):
        order_items = [order]
    for name, desc in order_items:
        builder = builder.order(name, desc=bool(desc))
    return builder


def fetch_all(table, select='*', eq=None, gte=None, lte=None, neq=None, in_=None, order=None, limit=None):
    builder = supabase.table(table).select(select)
    builder = _apply_filters(builder, eq=eq, gte=gte, lte=lte, neq=neq, in_=in_)
    builder = _apply_order(builder, order)
    if limit:
        builder = builder.limit(limit)
    response = builder.execute()
    return response.data or []


def fetch_one(table, select='*', eq=None, gte=None, lte=None, neq=None):
    items = fetch_all(table, select=select, eq=eq, gte=gte, lte=lte, neq=neq, limit=1)
    return items[0] if items else None


def fetch_by_ids(table, ids, select='*'):
    if not ids:
        return []
    return fetch_all(table, select=select, in_={'id': ids})


def insert_row(table, row, returning='*'):
    response = supabase.table(table).insert(row).select(returning).execute()
    return response.data[0] if response.data else None


def update_row(table, row, eq):
    response = supabase.table(table).update(row).match(eq).select('*').execute()
    return response.data[0] if response.data else None


def delete_rows(table, eq):
    response = supabase.table(table).delete().match(eq).execute()
    return response.data or []


def count_rows(table, eq=None, gte=None, lte=None, neq=None):
    builder = supabase.table(table).select('id', count='exact')
    builder = _apply_filters(builder, eq=eq, gte=gte, lte=lte, neq=neq)
    response = builder.execute()
    return int(response.count or 0)


def generate_booking_id():
    """Generate unique booking ID."""
    return f"HOSP-{datetime.now().year}-{''.join(random.choices('0123456789', k=4))}"


def generate_slots_for_doctor(doctor_id, doctor):
    """Generate appointment slots for a doctor in Supabase."""
    slots = []

    # Handle time fields — Supabase returns 'HH:MM:SS' format
    start_str = str(doctor['start_time'])[:5]
    end_str = str(doctor['end_time'])[:5]
    start = datetime.strptime(start_str, '%H:%M')
    end = datetime.strptime(end_str, '%H:%M')
    duration = timedelta(minutes=doctor['slot_duration_mins'])

    for day_offset in range(1, 8):
        slot_date = date.today() + timedelta(days=day_offset)
        current = start
        count = 0
        while current < end and count < doctor['max_patients_per_day']:
            slots.append({
                'doctor_id': doctor_id,
                'slot_date': slot_date.isoformat(),
                'slot_time': current.strftime('%H:%M')
            })
            current += duration
            count += 1

    if slots:
        supabase.table('slots').delete().match({'doctor_id': doctor_id}).execute()
        supabase.table('slots').insert(slots).execute()
