from db_connection import close_connection
from passenger import passenger_menu
from operator_module import operator_menu
from admin import admin_menu


def main_menu():
    """Run the main CLI menu for the Bus Reservation System."""
    while True:
        print("\n===================================")
        print("     BUS RESERVATION SYSTEM")
        print("===================================")
        print("1. Passenger")
        print("2. Operator")
        print("3. Administrator")
        print("4. Exit")

        choice = input("Enter Choice: ").strip()

        if choice == '1':
            passenger_menu()
        elif choice == '2':
            operator_menu()
        elif choice == '3':
            admin_menu()
        elif choice == '4':
            close_connection()
            print("Thank You")
            break
        else:
            print("Invalid Choice")


if __name__ == "__main__":
    main_menu()
