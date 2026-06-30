import sqlite3

DB = "database/hospital.db"


def connect():
    return sqlite3.connect(DB)


# ---------------- Book Appointment ----------------

def book_appointment():

    conn = connect()
    cursor = conn.cursor()

    patient_id = int(input("Enter Patient ID: "))
    doctor_id = int(input("Enter Doctor ID: "))
    appointment_date = input("Enter Appointment Date (DD-MM-YYYY): ")
    appointment_time = input("Enter Appointment Time (HH:MM): ")

    cursor.execute("""
        INSERT INTO appointments
        (patient_id,doctor_id,appointment_date,appointment_time,status)
        VALUES(?,?,?,?,?)
    """,
    (patient_id,doctor_id,appointment_date,appointment_time,"Booked"))

    conn.commit()
    conn.close()

    print("\n✅ Appointment Booked Successfully!\n")


# ---------------- View Appointments ----------------

def view_appointments():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
        appointment_id,
        patient_id,
        doctor_id,
        appointment_date,
        appointment_time,
        status
        FROM appointments
    """)

    appointments = cursor.fetchall()

    print("\n========= APPOINTMENT LIST =========\n")

    if len(appointments)==0:

        print("No Appointments Found.")

    else:

        for app in appointments:

            print(f"""
Appointment ID : {app[0]}
Patient ID     : {app[1]}
Doctor ID      : {app[2]}
Date           : {app[3]}
Time           : {app[4]}
Status         : {app[5]}
----------------------------------------
""")

    conn.close()


# ---------------- Cancel Appointment ----------------

def cancel_appointment():

    conn = connect()
    cursor = conn.cursor()

    appointment_id = int(input("Enter Appointment ID: "))

    cursor.execute("""
        UPDATE appointments
        SET status='Cancelled'
        WHERE appointment_id=?
    """,(appointment_id,))

    conn.commit()
    conn.close()

    print("✅ Appointment Cancelled Successfully!")