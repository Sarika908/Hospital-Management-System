import sqlite3

DB = "database/hospital.db"


def connect():
    return sqlite3.connect(DB)


def admin_login():

    print("\n=================================")
    print("     HOSPITAL ADMIN LOGIN")
    print("=================================")

    username = input("Username : ")
    password = input("Password : ")

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM admin
        WHERE username=? AND password=?
    """, (username, password))

    admin = cursor.fetchone()

    conn.close()

    if admin:
        print("\n✅ Login Successful!\n")
        return True

    else:
        print("\n❌ Invalid Username or Password!\n")
        return False


def logout():
    print("\n👋 Logged Out Successfully!\n")