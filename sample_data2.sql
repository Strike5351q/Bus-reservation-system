-- ===============================================
--   BUS RESERVATION SYSTEM - SAMPLE PASSENGERS & BOOKINGS
--   Run AFTER bus_reservation.sql (and optionally sample_data.sql)
--   Adds 20 passengers and 24 bookings
-- ===============================================

USE bus_reservation;

-- ---------------- SAMPLE PASSENGERS (20) ----------------
INSERT INTO passengers (passenger_name, mobile, age, gender) VALUES
('Aarav Mehta',      '9811100001', 28, 'Male'),
('Priya Nair',       '9811100002', 25, 'Female'),
('Rohan Verma',      '9811100003', 34, 'Male'),
('Sneha Kulkarni',   '9811100004', 29, 'Female'),
('Vikram Singh',     '9811100005', 41, 'Male'),
('Ananya Iyer',      '9811100006', 23, 'Female'),
('Karan Malhotra',   '9811100007', 31, 'Male'),
('Pooja Deshmukh',   '9811100008', 27, 'Female'),
('Siddharth Joshi',  '9811100009', 36, 'Male'),
('Neha Gupta',       '9811100010', 24, 'Female'),
('Arjun Reddy',      '9811100011', 30, 'Male'),
('Kavya Menon',      '9811100012', 26, 'Female'),
('Manish Tiwari',    '9811100013', 45, 'Male'),
('Divya Sharma',     '9811100014', 32, 'Female'),
('Nikhil Kapoor',    '9811100015', 22, 'Male'),
('Ritu Chatterjee',  '9811100016', 38, 'Female'),
('Deepak Yadav',     '9811100017', 29, 'Male'),
('Meera Krishnan',   '9811100018', 33, 'Female'),
('Harsh Patel',      '9811100019', 27, 'Male'),
('Aditi Joshi',      '9811100020', 21, 'Female');

-- ---------------- SAMPLE BOOKINGS (24) ----------------
-- Joins by mobile and bus_name so IDs resolve safely even if other rows exist.
INSERT INTO bookings (passenger_id, bus_id, journey_date, seat_no, fare)
SELECT p.passenger_id, b.bus_id, v.journey_date, v.seat_no, v.fare
FROM (
    SELECT '9811100001' AS mobile, 'Volvo Express'      AS bus_name, '2026-12-20' AS journey_date,  1 AS seat_no,  550.00 AS fare
    UNION ALL SELECT '9811100002', 'Volvo Express',      '2026-12-20',  2,  550.00
    UNION ALL SELECT '9811100003', 'Volvo Express',      '2026-12-20',  5,  550.00
    UNION ALL SELECT '9811100004', 'Night Rider',        '2026-12-20',  4,  480.00
    UNION ALL SELECT '9811100005', 'Night Rider',        '2026-12-20',  7,  480.00
    UNION ALL SELECT '9811100006', 'Royal Cruiser',      '2026-12-21',  3,  600.00
    UNION ALL SELECT '9811100007', 'Royal Cruiser',      '2026-12-21',  8,  600.00
    UNION ALL SELECT '9811100008', 'Pink City Express',  '2026-12-21', 10,  520.00
    UNION ALL SELECT '9811100009', 'Desert Queen AC',    '2026-12-21', 12,  750.00
    UNION ALL SELECT '9811100010', 'Taj Express Volvo',  '2026-12-22',  6,  490.00
    UNION ALL SELECT '9811100011', 'Sky Travels',        '2026-12-22',  9,  580.00
    UNION ALL SELECT '9811100012', 'Himalayan Volvo',    '2026-12-22', 11,  720.00
    UNION ALL SELECT '9811100013', 'Gomti Nightliner',   '2026-12-22', 14,  950.00
    UNION ALL SELECT '9811100014', 'Sahyadri Express',   '2026-12-23',  3,  380.00
    UNION ALL SELECT '9811100015', 'Deccan Queen Volvo', '2026-12-23',  5,  450.00
    UNION ALL SELECT '9811100016', 'Godavari Travels',   '2026-12-23',  8,  410.00
    UNION ALL SELECT '9811100017', 'Diamond City Volvo', '2026-12-23', 15,  680.00
    UNION ALL SELECT '9811100018', 'Cauvery Express',    '2026-12-24',  2,  350.00
    UNION ALL SELECT '9811100019', 'Coromandel Volvo',   '2026-12-24',  6,  790.00
    UNION ALL SELECT '9811100020', 'Marina Nightliner',  '2026-12-24', 18,  850.00
    UNION ALL SELECT '9811100001', 'Charminar Volvo',    '2026-12-25',  4, 1100.00
    UNION ALL SELECT '9811100002', 'Nilgiri Cruiser',    '2026-12-25',  9,  920.00
    UNION ALL SELECT '9811100005', 'Krishna Express',    '2026-12-25', 13,  540.00
    UNION ALL SELECT '9811100011', 'Sabarmati Express',  '2026-12-25',  1,  260.00
) AS v
JOIN passengers p ON p.mobile = v.mobile
JOIN buses b ON b.bus_name = v.bus_name;
