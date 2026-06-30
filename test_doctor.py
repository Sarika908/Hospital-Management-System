from doctor import *

while True:

    print("\n===== DOCTOR MANAGEMENT =====")
    print("1. Add Doctor")
    print("2. View Doctors")
    print("3. Search Doctor")
    print("4. Update Doctor")
    print("5. Delete Doctor")
    print("6. Exit")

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