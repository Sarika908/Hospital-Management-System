from medicine import *

while True:

    print("\n====== MEDICINE MANAGEMENT ======")
    print("1. Add Medicine")
    print("2. View Medicines")
    print("3. Search Medicine")
    print("4. Update Medicine")
    print("5. Delete Medicine")
    print("6. Low Stock Report")
    print("7. Exit")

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
        print("Exiting Medicine Management...")
        break

    else:
        print("❌ Invalid Choice!")