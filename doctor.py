import sqlite3

DB = "database/hospital.db"


def connect():
    return sqlite3.connect(DB)


# ---------------- Add Doctor ----------------

def add_doctor():
    conn = connect()
    cursor = conn.cursor()

    name = input("Enter Doctor Name: ")
    specialization = input("Enter Specialization: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    cursor.execute("""
        INSERT INTO doctors(name, specialization, phone, email)
        VALUES (?, ?, ?, ?)
    """, (name, specialization, phone, email))

    conn.commit()
    conn.close()

    print("\n✅ Doctor Added Successfully!\n")


# ---------------- View Doctors ----------------

def view_doctors():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM doctors")
    doctors = cursor.fetchall()

    print("\n========== DOCTOR LIST ==========\n")

    if len(doctors) == 0:
        print("No doctors found.")

    else:
        for doctor in doctors:

            print(f"""
Doctor ID      : {doctor[0]}
Name           : {doctor[1]}
Specialization : {doctor[2]}
Phone          : {doctor[3]}
Email          : {doctor[4]}
--------------------------------------------
""")

    conn.close()


# ---------------- Search Doctor ----------------

def search_doctor():

    conn = connect()
    cursor = conn.cursor()

    name = input("Enter Doctor Name: ")

    cursor.execute(
        "SELECT * FROM doctors WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    doctors = cursor.fetchall()

    if doctors:

        for doctor in doctors:
            print(doctor)

    else:
        print("Doctor Not Found.")

    conn.close()


# ---------------- Update Doctor ----------------

def update_doctor():

    conn = connect()
    cursor = conn.cursor()

    doctor_id = int(input("Enter Doctor ID: "))

    name = input("New Name: ")
    specialization = input("New Specialization: ")
    phone = input("New Phone: ")
    email = input("New Email: ")

    cursor.execute("""
        UPDATE doctors
        SET
        name=?,
        specialization=?,
        phone=?,
        email=?
        WHERE doctor_id=?
    """,
    (name, specialization, phone, email, doctor_id)
    )

    conn.commit()
    conn.close()

    print("✅ Doctor Updated Successfully!")


# ---------------- Delete Doctor ----------------

def delete_doctor():

    conn = connect()
    cursor = conn.cursor()

    doctor_id = int(input("Enter Doctor ID: "))

    cursor.execute(
        "DELETE FROM doctors WHERE doctor_id=?",
        (doctor_id,)
    )

    conn.commit()
    conn.close()

    print("✅ Doctor Deleted Successfully!")