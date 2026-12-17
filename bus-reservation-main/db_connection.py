import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import mysql.connector

load_dotenv(Path(__file__).resolve().parent / ".env")


def create_connection():
    """Create and return a MySQL database connection."""
    try:
        return mysql.connector.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ.get("DB_PASSWORD", ""),
            database=os.environ.get("DB_NAME", "bus_reservation"),
        )
    except mysql.connector.Error as err:
        print(f"Database connection failed: {err}")
        print(
            "Make sure MySQL is running, bus_reservation.sql has been executed, "
            "and DB_HOST / DB_USER / DB_PASSWORD / DB_NAME are configured."
        )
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
