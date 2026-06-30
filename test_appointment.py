from appointment import *

while True:

    print("\n===== APPOINTMENT MENU =====")
    print("1. Book Appointment")
    print("2. View Appointments")
    print("3. Cancel Appointment")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        book_appointment()

    elif choice == "2":
        view_appointments()

    elif choice == "3":
        cancel_appointment()

    elif choice == "4":
        break

    else:
        print("Invalid Choice!")