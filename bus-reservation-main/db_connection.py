import sys
import mysql.connector


def create_connection():
    """Ask for MySQL credentials and return a database connection."""
    print("=== Database Login ===")
    host = input("Host (default: localhost): ").strip() or "localhost"
    user = input("Username (default: root): ").strip() or "root"
    password = input("Password (leave blank if none): ")
    database = input("Database (default: bus_reservation): ").strip() or "bus_reservation"

    try:
        return mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
        )
    except mysql.connector.Error as err:
        print(f"Database connection failed: {err}")
        print("Make sure MySQL is running and bus_reservation.sql has been executed.")
        sys.exit(1)


mycon = create_connection()
mycursor = mycon.cursor()


def close_connection():
    """Close the shared database cursor and connection."""
    if mycursor:
        mycursor.close()
    if mycon and mycon.is_connected():
        mycon.close()


def get_int(prompt, min_value=None):
    """Prompt until the user enters a valid integer (optionally >= min_value)."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if min_value is not None and value < min_value:
            print(f"Value must be at least {min_value}.")
            continue
        return value


def get_float(prompt, min_value=None):
    """Prompt until the user enters a valid number (optionally >= min_value)."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        if min_value is not None and value < min_value:
            print(f"Value must be at least {min_value}.")
            continue
        return value


def get_non_empty(prompt):
    """Prompt until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")
