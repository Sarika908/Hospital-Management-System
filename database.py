import sqlite3

conn = sqlite3.connect("database/hospital.db")
cursor = conn.cursor()

# -------------------- Doctors --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT,
    phone TEXT,
    email TEXT
)
""")

# -------------------- Patients --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS patients(
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    phone TEXT,
    address TEXT
)
""")

# -------------------- Appointments --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments(
    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date TEXT,
    appointment_time TEXT,
    status TEXT
)
""")

# -------------------- Medicines --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS medicines(
    medicine_id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_name TEXT,
    stock INTEGER,
    price REAL
)
""")

# -------------------- Billing --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS billing(
    bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    amount REAL,
    payment_status TEXT
)
""")

# -------------------- Admin --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS admin(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

# Default Admin

cursor.execute("""
INSERT OR IGNORE INTO admin(id,username,password)
VALUES(1,'admin','admin123')
""")

conn.commit()
conn.close()

print("Hospital Database Created Successfully!")