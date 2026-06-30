from login import admin_login, logout

while True:

    print("\n========== LOGIN ==========")
    print("1. Login")
    print("2. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        if admin_login():
            print("Welcome Administrator!")
            logout()

    elif choice == "2":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")