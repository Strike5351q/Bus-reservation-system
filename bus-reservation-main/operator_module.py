from datetime import datetime
import mysql.connector
from db_connection import mycon, mycursor, get_int, get_non_empty


def _get_valid_time(prompt):
    """Prompt until the user enters a time in HH:MM or HH:MM:SS format."""
    while True:
        value = input(prompt).strip()
        for fmt in ("%H:%M:%S", "%H:%M"):
            try:
                return datetime.strptime(value, fmt).strftime("%H:%M:%S")
            except ValueError:
                continue
        print("Invalid time format. Please use HH:MM or HH:MM:SS (24-hour).")


def add_bus():
    """Add a new bus to the database."""
    name = get_non_empty("Bus Name: ")
    source = get_non_empty("Source City: ")
    destination = get_non_empty("Destination City: ")
    departure = _get_valid_time("Departure Time (HH:MM or HH:MM:SS): ")
    arrival = _get_valid_time("Arrival Time (HH:MM or HH:MM:SS): ")
    seats = get_int("Total Seats: ", min_value=1)

    query = """
        INSERT INTO buses
        (bus_name, source_city, destination_city, departure_time, arrival_time, total_seats)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    try:
        mycursor.execute(query, (name, source, destination, departure, arrival, seats))
        mycon.commit()
        print(f"Bus Added Successfully (Bus ID: {mycursor.lastrowid})")
    except mysql.connector.Error as err:
        mycon.rollback()
        print(f"Error adding bus: {err}")


def view_buses():
    """Display all buses in the database."""
    mycursor.execute(
        """
        SELECT bus_id, bus_name, source_city, destination_city,
               departure_time, arrival_time, total_seats
        FROM buses
        """
    )
    records = mycursor.fetchall()

    if not records:
        print("No buses found.")
        return

    print("\n--- All Buses ---")
    for bus_id, name, src, dst, dep, arr, seats in records:
        print(
            f"ID: {bus_id} | {name} | {src} -> {dst} | "
            f"Dep: {dep} | Arr: {arr} | Seats: {seats}"
        )


def update_bus():
    """Update the total seat count of an existing bus."""
    bus_id = get_int("Bus ID: ", min_value=1)
    seats = get_int("New Seat Count: ", min_value=1)

    try:
        mycursor.execute(
            "UPDATE buses SET total_seats = %s WHERE bus_id = %s",
            (seats, bus_id),
        )
        mycon.commit()
        if mycursor.rowcount == 0:
            print("Bus Not Found")
        else:
            print("Bus Updated")
    except mysql.connector.Error as err:
        mycon.rollback()
        print(f"Error updating bus: {err}")


def add_route():
    """Add a new route to the database."""
    source = get_non_empty("Source City: ")
    destination = get_non_empty("Destination City: ")
    distance = get_int("Distance KM: ", min_value=1)

    query = """
        INSERT INTO routes (source_city, destination_city, distance_km)
        VALUES (%s, %s, %s)
    """
    try:
        mycursor.execute(query, (source, destination, distance))
        mycon.commit()
        print(f"Route Added (Route ID: {mycursor.lastrowid})")
    except mysql.connector.Error as err:
        mycon.rollback()
        print(f"Error adding route: {err}")


def passenger_list():
    """Display all registered passengers."""
    mycursor.execute(
        "SELECT passenger_id, passenger_name, mobile, age, gender FROM passengers"
    )
    records = mycursor.fetchall()

    if not records:
        print("No passengers found.")
        return

    print("\n--- List of Passengers ---")
    for p_id, name, mobile, age, gender in records:
        print(
            f"ID: {p_id} | Name: {name} | Mobile: {mobile} | "
            f"Age: {age} | Gender: {gender}"
        )


def operator_menu():
    """Display and handle the Operator menu."""
    while True:
        print("\n----- OPERATOR MENU -----")
        print("1 Add Bus")
        print("2 View Buses")
        print("3 Update Bus")
        print("4 Add Route")
        print("5 Passenger List")
        print("6 Back")

        ch = input("Choice: ").strip()

        if ch == '1':
            add_bus()
        elif ch == '2':
            view_buses()
        elif ch == '3':
            update_bus()
        elif ch == '4':
            add_route()
        elif ch == '5':
            passenger_list()
        elif ch == '6':
            break
        else:
            print("Invalid Choice")
