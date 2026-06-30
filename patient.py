import sqlite3

DB = "database/hospital.db"


def connect():
    return sqlite3.connect(DB)


# ---------------- Add Patient ----------------

def add_patient():

    conn = connect()
    cursor = conn.cursor()

    name = input("Enter Patient Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")
    phone = input("Enter Phone Number: ")
    address = input("Enter Address: ")

    cursor.execute("""
        INSERT INTO patients(name,age,gender,phone,address)
        VALUES(?,?,?,?,?)
    """,(name,age,gender,phone,address))

    conn.commit()
    conn.close()

    print("\n✅ Patient Added Successfully!\n")


# ---------------- View Patients ----------------

def view_patients():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")

    patients = cursor.fetchall()

    print("\n========== PATIENT LIST ==========\n")

    if len(patients)==0:

        print("No Patients Found.")

    else:

        for patient in patients:

            print(f"""
Patient ID : {patient[0]}
Name       : {patient[1]}
Age        : {patient[2]}
Gender     : {patient[3]}
Phone      : {patient[4]}
Address    : {patient[5]}
---------------------------------------
""")

    conn.close()


# ---------------- Search Patient ----------------

def search_patient():

    conn = connect()
    cursor = conn.cursor()

    name = input("Enter Patient Name: ")

    cursor.execute(
        "SELECT * FROM patients WHERE name LIKE ?",
        ('%'+name+'%',)
    )

    patients = cursor.fetchall()

    if patients:

        for patient in patients:

            print(patient)

    else:

        print("❌ Patient Not Found.")

    conn.close()


# ---------------- Update Patient ----------------

def update_patient():

    conn = connect()
    cursor = conn.cursor()

    patient_id = int(input("Enter Patient ID: "))

    name = input("New Name: ")
    age = int(input("New Age: "))
    gender = input("New Gender: ")
    phone = input("New Phone: ")
    address = input("New Address: ")

    cursor.execute("""
        UPDATE patients
        SET
        name=?,
        age=?,
        gender=?,
        phone=?,
        address=?
        WHERE patient_id=?
    """,(name,age,gender,phone,address,patient_id))

    conn.commit()
    conn.close()

    print("✅ Patient Updated Successfully!")


# ---------------- Delete Patient ----------------

def delete_patient():

    conn = connect()
    cursor = conn.cursor()

    patient_id = int(input("Enter Patient ID: "))

    cursor.execute(
        "DELETE FROM patients WHERE patient_id=?",
        (patient_id,)
    )

    conn.commit()
    conn.close()

    print("✅ Patient Deleted Successfully!")