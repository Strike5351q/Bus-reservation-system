-- ===============================================
--   BUS RESERVATION SYSTEM  -  MySQL Database
--   Run this file ONCE before running main.py
-- ===============================================

CREATE DATABASE IF NOT EXISTS bus_reservation;
USE bus_reservation;

-- 1. BUSES TABLE
CREATE TABLE IF NOT EXISTS buses (
    bus_id            INT AUTO_INCREMENT PRIMARY KEY,
    bus_name          VARCHAR(50)  NOT NULL,
    source_city       VARCHAR(40)  NOT NULL,
    destination_city  VARCHAR(40)  NOT NULL,
    departure_time    TIME         NOT NULL,
    arrival_time      TIME         NOT NULL,
    total_seats       INT          NOT NULL CHECK (total_seats > 0)
);

-- 2. ROUTES TABLE
CREATE TABLE IF NOT EXISTS routes (
    route_id          INT AUTO_INCREMENT PRIMARY KEY,
    source_city       VARCHAR(40) NOT NULL,
    destination_city  VARCHAR(40) NOT NULL,
    distance_km       INT         NOT NULL
);

-- 3. PASSENGERS TABLE
CREATE TABLE IF NOT EXISTS passengers (
    passenger_id    INT AUTO_INCREMENT PRIMARY KEY,
    passenger_name  VARCHAR(50) NOT NULL,
    mobile          VARCHAR(15) NOT NULL,
    age             INT,
    gender          VARCHAR(10)
);

-- 4. BOOKINGS TABLE
-- ON DELETE CASCADE: if a bus or passenger is deleted,
-- their bookings are deleted automatically.
-- UNIQUE: the same seat cannot be booked twice on the same bus and date.
CREATE TABLE IF NOT EXISTS bookings (
    booking_id    INT AUTO_INCREMENT PRIMARY KEY,
    passenger_id  INT NOT NULL,
    bus_id        INT NOT NULL,
    journey_date  DATE NOT NULL,
    seat_no       INT NOT NULL,
    fare          DECIMAL(8,2) NOT NULL,
    FOREIGN KEY (passenger_id) REFERENCES passengers(passenger_id) ON DELETE CASCADE,
    FOREIGN KEY (bus_id)       REFERENCES buses(bus_id)            ON DELETE CASCADE,
    UNIQUE (bus_id, journey_date, seat_no)
);

-- ---------- SAMPLE DATA (for testing) ----------
INSERT INTO buses (bus_name, source_city, destination_city, departure_time, arrival_time, total_seats) VALUES
('Volvo Express',  'Delhi',  'Jaipur', '06:00:00', '11:00:00', 40),
('Night Rider',    'Delhi',  'Agra',   '22:00:00', '03:00:00', 35),
('Royal Cruiser',  'Jaipur', 'Delhi',  '14:00:00', '19:00:00', 45);

INSERT INTO routes (source_city, destination_city, distance_km) VALUES
('Delhi',  'Jaipur', 280),
('Delhi',  'Agra',   233),
('Jaipur', 'Delhi',  280);
