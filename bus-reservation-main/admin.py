import mysql.connector
from db_connection import mycon, mycursor, get_int, get_non_empty


def _delete_by_id(table, id_column, prompt, label):
    """Delete a record by integer ID from the specified table."""
    record_id = get_int(prompt, min_value=1)
    try:
        mycursor.execute(f"DELETE FROM {table} WHERE {id_column} = %s", (record_id,))
        mycon.commit()
        if mycursor.rowcount == 0:
            print(f"{label} Not Found")
        else:
            print(f"{label} Deleted Successfully")
    except mysql.connector.Error as err:
        mycon.rollback()
        print(f"Error deleting {label.lower()}: {err}")


def delete_bus():
    """Delete a bus record by Bus ID."""
    _delete_by_id("buses", "bus_id", "Enter Bus ID: ", "Bus")


def delete_route():
    """Delete a route record by Route ID."""
    _delete_by_id("routes", "route_id", "Enter Route ID: ", "Route")


def delete_passenger():
    """Delete a passenger record by Passenger ID."""
    _delete_by_id("passengers", "passenger_id", "Passenger ID: ", "Passenger Record")


def view_all_bookings():
    """Display all booking records."""
    query = """
        SELECT b.booking_id, p.passenger_name, bu.bus_name,
               b.journey_date, b.seat_no, b.fare
        FROM bookings b
        JOIN passengers p ON b.passenger_id = p.passenger_id
        JOIN buses bu ON b.bus_id = bu.bus_id
        ORDER BY b.booking_id
    """
    mycursor.execute(query)
    records = mycursor.fetchall()

    if not records:
        print("No Booking Records Found")
        return

    print("\n--- All Booking Records ---")
    for b_id, p_name, bus_name, j_date, seat, fare in records:
        print(
            f"Booking ID: {b_id} | Passenger: {p_name} | Bus: {bus_name} | "
            f"Date: {j_date} | Seat: {seat} | Fare: {fare}"
        )


def update_passenger():
    """Update a passenger's mobile number."""
    passenger_id = get_int("Passenger ID: ", min_value=1)
    new_mobile = get_non_empty("New Mobile Number: ")

    try:
        mycursor.execute(
            "UPDATE passengers SET mobile = %s WHERE passenger_id = %s",
            (new_mobile, passenger_id),
        )
        mycon.commit()
        if mycursor.rowcount == 0:
            print("Passenger Not Found")
        else:
            print("Record Updated")
    except mysql.connector.Error as err:
        mycon.rollback()
        print(f"Error updating passenger: {err}")


def system_statistics():
    """Display total counts of buses, passengers, and bookings."""
    mycursor.execute(
        """
        SELECT
            (SELECT COUNT(*) FROM buses),
            (SELECT COUNT(*) FROM passengers),
            (SELECT COUNT(*) FROM bookings)
        """
    )
    buses, passengers, bookings = mycursor.fetchone()
    print(f"Total Buses: {buses}")
    print(f"Total Passengers: {passengers}")
    print(f"Total Bookings: {bookings}")


def admin_menu():
    """Display and handle the Admin menu."""
    while True:
        print("\n===== ADMIN MENU =====")
        print("1 Delete Bus")
        print("2 Delete Route")
        print("3 Delete Passenger")
        print("4 Update Passenger")
        print("5 View All Bookings")
        print("6 System Statistics")
        print("7 Back")

        ch = input("Choice: ").strip()

        if ch == '1':
            delete_bus()
        elif ch == '2':
            delete_route()
        elif ch == '3':
            delete_passenger()
        elif ch == '4':
            update_passenger()
        elif ch == '5':
            view_all_bookings()
        elif ch == '6':
            system_statistics()
        elif ch == '7':
            break
        else:
            print("Invalid Choice")
