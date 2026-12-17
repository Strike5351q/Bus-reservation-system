-- ===============================================
--   BUS RESERVATION SYSTEM  -  SQL QUERIES
--   (one query per function in the Python code)
--   %s in Python = a value typed by the user
-- ===============================================
USE bus_reservation;

-- ---------------- PASSENGER MODULE ----------------

-- search_bus()
SELECT * FROM buses
WHERE source_city = 'Delhi' AND destination_city = 'Jaipur';

-- check_seat_availability()  (step 1: total seats of the bus)
SELECT total_seats FROM buses WHERE bus_id = 1;
-- (step 2: seats already booked on that date; available = total - booked)
SELECT COUNT(*) FROM bookings WHERE bus_id = 1 AND journey_date = '2026-12-01';

-- book_ticket()  (step 1: insert passenger)
INSERT INTO passengers (passenger_name, mobile, age, gender)
VALUES ('Rahul Sharma', '9876543210', 17, 'Male');
-- (step 2: insert booking using the new passenger_id)
INSERT INTO bookings (passenger_id, bus_id, journey_date, seat_no, fare)
VALUES (1, 1, '2026-12-01', 5, 550.00);

-- view_ticket()
SELECT * FROM bookings WHERE booking_id = 1;

-- cancel_ticket()
DELETE FROM bookings WHERE booking_id = 1;

-- ---------------- OPERATOR MODULE ----------------

-- add_bus()
INSERT INTO buses (bus_name, source_city, destination_city, departure_time, arrival_time, total_seats)
VALUES ('Sky Travels', 'Delhi', 'Chandigarh', '07:00:00', '11:30:00', 40);

-- view_buses()
SELECT * FROM buses;

-- update_bus()
UPDATE buses SET total_seats = 50 WHERE bus_id = 1;

-- add_route()
INSERT INTO routes (source_city, destination_city, distance_km)
VALUES ('Delhi', 'Chandigarh', 250);

-- passenger_list()
SELECT * FROM passengers;

-- ---------------- ADMIN MODULE ----------------

-- delete_bus()
DELETE FROM buses WHERE bus_id = 1;

-- delete_route()
DELETE FROM routes WHERE route_id = 1;

-- delete_passenger()
DELETE FROM passengers WHERE passenger_id = 1;

-- update_passenger()
UPDATE passengers SET mobile = '9999999999' WHERE passenger_id = 1;

-- view_all_bookings()
SELECT * FROM bookings;

-- system_statistics()
SELECT COUNT(*) FROM buses;
SELECT COUNT(*) FROM passengers;
SELECT COUNT(*) FROM bookings;
