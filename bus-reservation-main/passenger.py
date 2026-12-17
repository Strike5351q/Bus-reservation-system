from datetime import datetime
import mysql.connector
from db_connection import mycon, mycursor, get_int, get_float, get_non_empty


def _get_valid_date(prompt):
    """Prompt until the user enters a date in YYYY-MM-DD format."""
    while True:
        value = input(prompt).strip()
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")


def search_bus():
    """Search buses matching source and destination cities."""
    source = get_non_empty("Enter Source City: ")
    destination = get_non_empty("Enter Destination City: ")

    query = """
        SELECT bus_id, bus_name, source_city, destination_city,
               departure_time, arrival_time, total_seats
        FROM buses
        WHERE source_city = %s AND destination_city = %s
    """
    mycursor.execute(query, (source, destination))
    records = mycursor.fetchall()

    if not records:
        print("No Bus Found")
        return

    print("\n--- Matching Buses ---")
    for bus_id, name, src, dst, dep, arr, seats in records:
        print(
            f"ID: {bus_id} | {name} | {src} -> {dst} | "
            f"Dep: {dep} | Arr: {arr} | Seats: {seats}"
        )


def check_seat_availability():
    """Check available seats for a bus on a given journey date."""
    bus_id = get_int("Enter Bus ID: ", min_value=1)
    journey_date = _get_valid_date("Enter Journey Date (YYYY-MM-DD): ")

    mycursor.execute("SELECT total_seats FROM buses WHERE bus_id = %s", (bus_id,))
    bus = mycursor.fetchone()
    if bus is None:
        print("Bus Not Found")
        return

    total = bus[0]
    mycursor.execute(
        "SELECT COUNT(*) FROM bookings WHERE bus_id = %s AND journey_date = %s",
        (bus_id, journey_date),
    )
    booked = mycursor.fetchone()[0]
    available = total - booked
    print(f"Available Seats on {journey_date} = {available} (of {total})")


def book_ticket():
    """Register a passenger and book a seat on a bus in a single transaction."""
    name = get_non_empty("Passenger Name: ")
    mobile = get_non_empty("Mobile Number: ")
    age = get_int("Age: ", min_value=1)
    gender = get_non_empty("Gender: ")

    bus_id = get_int("Bus ID: ", min_value=1)
    journey_date = _get_valid_date("Journey Date (YYYY-MM-DD): ")
    seat_no = get_int("Seat Number: ", min_value=1)
    fare = get_float("Fare: ", min_value=0.0)

    mycursor.execute("SELECT total_seats FROM buses WHERE bus_id = %s", (bus_id,))
    bus = mycursor.fetchone()
    if bus is None:
        print("Bus Not Found. Booking aborted.")
        return

    total_seats = bus[0]
    if seat_no > total_seats:
        print(f"Invalid Seat Number. This bus only has {total_seats} seats.")
        return

    try:
        mycursor.execute(
            """
            INSERT INTO passengers (passenger_name, mobile, age, gender)
            VALUES (%s, %s, %s, %s)
            """,
            (name, mobile, age, gender),
        )
        passenger_id = mycursor.lastrowid

        mycursor.execute(
            """
            INSERT INTO bookings (passenger_id, bus_id, journey_date, seat_no, fare)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (passenger_id, bus_id, journey_date, seat_no, fare),
        )
        booking_id = mycursor.lastrowid
        mycon.commit()
        print(
            f"Ticket Booked Successfully! "
            f"Booking ID: {booking_id}, Passenger ID: {passenger_id}"
        )
    except mysql.connector.Error as err:
        mycon.rollback()
        print(f"Booking failed: {err}")


def view_ticket():
    """Display full ticket details for a given booking ID."""
    booking_id = get_int("Booking ID: ", min_value=1)

    query = """
        SELECT b.booking_id, p.passenger_name, p.mobile,
               bu.bus_name, bu.source_city, bu.destination_city,
               b.journey_date, b.seat_no, b.fare
        FROM bookings b
        JOIN passengers p ON b.passenger_id = p.passenger_id
        JOIN buses bu ON b.bus_id = bu.bus_id
        WHERE b.booking_id = %s
    """
    mycursor.execute(query, (booking_id,))
    record = mycursor.fetchone()

    if not record:
        print("Booking Not Found")
        return

    b_id, p_name, mobile, bus_name, src, dst, j_date, seat, fare = record
    print("\n--- Booking Details ---")
    print(f"Booking ID  : {b_id}")
    print(f"Passenger   : {p_name} ({mobile})")
    print(f"Bus         : {bus_name} ({src} -> {dst})")
    print(f"Journey Date: {j_date}")
    print(f"Seat Number : {seat}")
    print(f"Fare        : {fare}")


def cancel_ticket():
    """Cancel a booking by booking ID."""
    booking_id = get_int("Booking ID: ", min_value=1)

    try:
        mycursor.execute("DELETE FROM bookings WHERE booking_id = %s", (booking_id,))
        mycon.commit()
        if mycursor.rowcount == 0:
            print("Booking Not Found")
        else:
            print("Booking Cancelled")
    except mysql.connector.Error as err:
        mycon.rollback()
        print(f"Error cancelling booking: {err}")


def passenger_menu():
    """Display and handle the Passenger menu."""
    while True:
        print("\n----- PASSENGER MENU -----")
        print("1 Search Bus")
        print("2 Check Seat Availability")
        print("3 Book Ticket")
        print("4 View Ticket")
        print("5 Cancel Ticket")
        print("6 Back")

        ch = input("Choice: ").strip()

        if ch == '1':
            search_bus()
        elif ch == '2':
            check_seat_availability()
        elif ch == '3':
            book_ticket()
        elif ch == '4':
            view_ticket()
        elif ch == '5':
            cancel_ticket()
        elif ch == '6':
            break
        else:
            print("Invalid Choice")
