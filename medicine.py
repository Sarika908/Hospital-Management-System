import sqlite3

DB = "database/hospital.db"


def connect():
    return sqlite3.connect(DB)


# ---------------- Add Medicine ----------------

def add_medicine():

    conn = connect()
    cursor = conn.cursor()

    name = input("Enter Medicine Name: ")
    stock = int(input("Enter Stock Quantity: "))
    price = float(input("Enter Price: "))

    cursor.execute("""
        INSERT INTO medicines
        (medicine_name, stock, price)
        VALUES (?, ?, ?)
    """, (name, stock, price))

    conn.commit()
    conn.close()

    print("\n✅ Medicine Added Successfully!\n")


# ---------------- View Medicines ----------------

def view_medicines():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM medicines")

    medicines = cursor.fetchall()

    print("\n========== MEDICINE LIST ==========\n")

    if not medicines:
        print("No medicines available.")

    else:
        for med in medicines:

            print(f"""
Medicine ID   : {med[0]}
Medicine Name : {med[1]}
Stock         : {med[2]}
Price         : ₹{med[3]:.2f}
----------------------------------------
""")

    conn.close()


# ---------------- Search Medicine ----------------

def search_medicine():

    conn = connect()
    cursor = conn.cursor()

    keyword = input("Enter Medicine Name: ")

    cursor.execute("""
        SELECT * FROM medicines
        WHERE medicine_name LIKE ?
    """, ('%' + keyword + '%',))

    medicines = cursor.fetchall()

    if medicines:

        print("\nSearch Result\n")

        for med in medicines:

            print(f"""
Medicine ID   : {med[0]}
Medicine Name : {med[1]}
Stock         : {med[2]}
Price         : ₹{med[3]:.2f}
----------------------------------------
""")

    else:
        print("❌ Medicine Not Found.")

    conn.close()


# ---------------- Update Medicine ----------------

def update_medicine():

    conn = connect()
    cursor = conn.cursor()

    medicine_id = int(input("Enter Medicine ID: "))

    name = input("New Medicine Name: ")
    stock = int(input("New Stock: "))
    price = float(input("New Price: "))

    cursor.execute("""
        UPDATE medicines
        SET
        medicine_name=?,
        stock=?,
        price=?
        WHERE medicine_id=?
    """, (name, stock, price, medicine_id))

    conn.commit()
    conn.close()

    print("✅ Medicine Updated Successfully!")


# ---------------- Delete Medicine ----------------

def delete_medicine():

    conn = connect()
    cursor = conn.cursor()

    medicine_id = int(input("Enter Medicine ID: "))

    cursor.execute("""
        DELETE FROM medicines
        WHERE medicine_id=?
    """, (medicine_id,))

    conn.commit()
    conn.close()

    print("✅ Medicine Deleted Successfully!")


# ---------------- Low Stock Report ----------------

def low_stock():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM medicines
        WHERE stock < 10
    """)

    medicines = cursor.fetchall()

    print("\n======= LOW STOCK MEDICINES =======\n")

    if medicines:

        for med in medicines:

            print(f"""
Medicine ID   : {med[0]}
Medicine Name : {med[1]}
Stock         : {med[2]}
Price         : ₹{med[3]:.2f}
----------------------------------------
""")

    else:
        print("✅ No medicines are low in stock.")

    conn.close()