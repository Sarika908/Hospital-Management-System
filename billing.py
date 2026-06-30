import sqlite3

DB = "database/hospital.db"


def connect():
    return sqlite3.connect(DB)


# ---------------- Generate Bill ----------------

def generate_bill():

    conn = connect()
    cursor = conn.cursor()

    patient_id = int(input("Enter Patient ID: "))
    amount = float(input("Enter Bill Amount: "))
    payment_status = input("Payment Status (Paid/Pending): ")

    cursor.execute("""
        INSERT INTO billing
        (patient_id, amount, payment_status)
        VALUES (?, ?, ?)
    """, (patient_id, amount, payment_status))

    conn.commit()
    conn.close()

    print("\n✅ Bill Generated Successfully!\n")


# ---------------- View Bills ----------------

def view_bills():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM billing")

    bills = cursor.fetchall()

    print("\n========== BILL LIST ==========\n")

    if not bills:
        print("No bills found.")

    else:
        for bill in bills:

            print(f"""
Bill ID        : {bill[0]}
Patient ID     : {bill[1]}
Amount         : ₹{bill[2]:.2f}
Payment Status : {bill[3]}
---------------------------------------
""")

    conn.close()


# ---------------- Search Bill ----------------

def search_bill():

    conn = connect()
    cursor = conn.cursor()

    patient_id = int(input("Enter Patient ID: "))

    cursor.execute("""
        SELECT * FROM billing
        WHERE patient_id=?
    """, (patient_id,))

    bills = cursor.fetchall()

    if bills:

        for bill in bills:

            print(f"""
Bill ID        : {bill[0]}
Patient ID     : {bill[1]}
Amount         : ₹{bill[2]:.2f}
Payment Status : {bill[3]}
---------------------------------------
""")

    else:
        print("❌ Bill Not Found.")

    conn.close()


# ---------------- Update Payment ----------------

def update_payment():

    conn = connect()
    cursor = conn.cursor()

    bill_id = int(input("Enter Bill ID: "))
    status = input("Enter New Status (Paid/Pending): ")

    cursor.execute("""
        UPDATE billing
        SET payment_status=?
        WHERE bill_id=?
    """, (status, bill_id))

    conn.commit()
    conn.close()

    print("✅ Payment Status Updated Successfully!")


# ---------------- Delete Bill ----------------

def delete_bill():

    conn = connect()
    cursor = conn.cursor()

    bill_id = int(input("Enter Bill ID: "))

    cursor.execute("""
        DELETE FROM billing
        WHERE bill_id=?
    """, (bill_id,))

    conn.commit()
    conn.close()

    print("✅ Bill Deleted Successfully!")