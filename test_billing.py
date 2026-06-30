from billing import *

while True:

    print("\n====== BILLING SYSTEM ======")
    print("1. Generate Bill")
    print("2. View Bills")
    print("3. Search Bill")
    print("4. Update Payment Status")
    print("5. Delete Bill")
    print("6. Exit")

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
        print("Exiting Billing System...")
        break

    else:
        print("❌ Invalid Choice!")