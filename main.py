from login import admin_login
from dashboard import show_dashboard

from doctor import (
    add_doctor,
    view_doctors,
    search_doctor,
    update_doctor,
    delete_doctor
)

from patient import (
    add_patient,
    view_patients,
    search_patient,
    update_patient,
    delete_patient
)

from appointment import (
    book_appointment,
    view_appointments,
    cancel_appointment
)

from medicine import (
    add_medicine,
    view_medicines,
    search_medicine,
    update_medicine,
    delete_medicine,
    low_stock
)

from billing import (
    generate_bill,
    view_bills,
    search_bill,
    update_payment,
    delete_bill
)


# ---------------- Doctor Menu ----------------

def doctor_menu():

    while True:

        print("\n========== DOCTOR MANAGEMENT ==========")
        print("1. Add Doctor")
        print("2. View Doctors")
        print("3. Search Doctor")
        print("4. Update Doctor")
        print("5. Delete Doctor")
        print("6. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_doctor()

        elif choice == "2":
            view_doctors()

        elif choice == "3":
            search_doctor()

        elif choice == "4":
            update_doctor()

        elif choice == "5":
            delete_doctor()

        elif choice == "6":
            break

        else:
            print("Invalid Choice!")


# ---------------- Patient Menu ----------------

def patient_menu():

    while True:

        print("\n========== PATIENT MANAGEMENT ==========")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Search Patient")
        print("4. Update Patient")
        print("5. Delete Patient")
        print("6. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_patient()

        elif choice == "2":
            view_patients()

        elif choice == "3":
            search_patient()

        elif choice == "4":
            update_patient()

        elif choice == "5":
            delete_patient()

        elif choice == "6":
            break

        else:
            print("Invalid Choice!")


# ---------------- Appointment Menu ----------------

def appointment_menu():

    while True:

        print("\n========== APPOINTMENT MANAGEMENT ==========")
        print("1. Book Appointment")
        print("2. View Appointments")
        print("3. Cancel Appointment")
        print("4. Back")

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


# ---------------- Medicine Menu ----------------

def medicine_menu():

    while True:

        print("\n========== MEDICINE MANAGEMENT ==========")
        print("1. Add Medicine")
        print("2. View Medicines")
        print("3. Search Medicine")
        print("4. Update Medicine")
        print("5. Delete Medicine")
        print("6. Low Stock Report")
        print("7. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_medicine()

        elif choice == "2":
            view_medicines()

        elif choice == "3":
            search_medicine()

        elif choice == "4":
            update_medicine()

        elif choice == "5":
            delete_medicine()

        elif choice == "6":
            low_stock()

        elif choice == "7":
            break

        else:
            print("Invalid Choice!")


# ---------------- Billing Menu ----------------

def billing_menu():

    while True:

        print("\n========== BILLING MANAGEMENT ==========")
        print("1. Generate Bill")
        print("2. View Bills")
        print("3. Search Bill")
        print("4. Update Payment Status")
        print("5. Delete Bill")
        print("6. Back")

        choice = input("Enter Choice: ")

        if choice == "1":
            generate_bill()

        elif choice == "2":
            view_bills()

        elif choice == "3":
            search_bill()

        elif choice == "4":
            update_payment()

        elif choice == "5":
            delete_bill()

        elif choice == "6":
            break

        else:
            print("Invalid Choice!")


# ---------------- Main Program ----------------

def main():

    print("=" * 50)
    print("      HOSPITAL MANAGEMENT SYSTEM")
    print("=" * 50)

    if not admin_login():
        return

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Dashboard")
        print("2. Doctor Management")
        print("3. Patient Management")
        print("4. Appointment Management")
        print("5. Medicine Management")
        print("6. Billing Management")
        print("7. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            show_dashboard()

        elif choice == "2":
            doctor_menu()

        elif choice == "3":
            patient_menu()

        elif choice == "4":
            appointment_menu()

        elif choice == "5":
            medicine_menu()

        elif choice == "6":
            billing_menu()

        elif choice == "7":
            print("\nThank you for using Hospital Management System!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()