import sqlite3

DB = "database/hospital.db"


def connect():
    return sqlite3.connect(DB)


def get_count(table_name):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]

    conn.close()
    return count


def get_pending_bills():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM billing
        WHERE payment_status='Pending'
    """)

    count = cursor.fetchone()[0]

    conn.close()
    return count


def show_dashboard():

    doctors = get_count("doctors")
    patients = get_count("patients")
    appointments = get_count("appointments")
    medicines = get_count("medicines")
    bills = get_count("billing")
    pending = get_pending_bills()

    print("\n")
    print("=" * 50)
    print("        HOSPITAL MANAGEMENT SYSTEM")
    print("=" * 50)
    print(f"Total Doctors       : {doctors}")
    print(f"Total Patients      : {patients}")
    print(f"Appointments        : {appointments}")
    print(f"Medicines           : {medicines}")
    print(f"Total Bills         : {bills}")
    print(f"Pending Bills       : {pending}")
    print("=" * 50)