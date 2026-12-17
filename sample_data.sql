-- ===============================================
--   BUS RESERVATION SYSTEM - SAMPLE DATA
--   Run AFTER bus_reservation.sql
--   Adds 24 practical routes and 36 buses
-- ===============================================

USE bus_reservation;

-- ---------------- SAMPLE ROUTES (24) ----------------
INSERT INTO routes (source_city, destination_city, distance_km) VALUES
('Delhi',     'Lucknow',     555),
('Lucknow',   'Delhi',       555),
('Delhi',     'Dehradun',    255),
('Dehradun',  'Delhi',       255),
('Delhi',     'Chandigarh',  250),
('Chandigarh','Delhi',       250),
('Agra',      'Delhi',       233),
('Jaipur',    'Agra',        240),
('Mumbai',    'Pune',        150),
('Pune',      'Mumbai',      150),
('Mumbai',    'Nashik',      167),
('Nashik',    'Mumbai',      167),
('Mumbai',    'Surat',       280),
('Surat',     'Mumbai',      280),
('Ahmedabad', 'Vadodara',    110),
('Vadodara',  'Ahmedabad',   110),
('Bengaluru', 'Mysuru',      145),
('Mysuru',    'Bengaluru',   145),
('Bengaluru', 'Chennai',     346),
('Chennai',   'Bengaluru',   346),
('Bengaluru', 'Hyderabad',   570),
('Hyderabad', 'Bengaluru',   570),
('Chennai',   'Coimbatore',  505),
('Hyderabad', 'Vijayawada',  275);

-- ---------------- SAMPLE BUSES (36) ----------------
INSERT INTO buses (bus_name, source_city, destination_city, departure_time, arrival_time, total_seats) VALUES
-- North India corridors
('Pink City Express',   'Delhi',      'Jaipur',     '08:30:00', '13:30:00', 45),
('Desert Queen AC',     'Delhi',      'Jaipur',     '23:00:00', '04:15:00', 36),
('Rajputana Deluxe',    'Jaipur',     'Delhi',      '07:00:00', '12:15:00', 40),
('Taj Express Volvo',   'Delhi',      'Agra',       '06:30:00', '10:30:00', 42),
('Yamuna Cruiser',      'Agra',       'Delhi',      '16:00:00', '20:00:00', 40),
('Sky Travels',         'Delhi',      'Chandigarh', '07:00:00', '11:30:00', 40),
('Himalayan Volvo',     'Delhi',      'Chandigarh', '18:00:00', '22:30:00', 36),
('Shivalik Express',    'Chandigarh', 'Delhi',      '06:00:00', '10:30:00', 40),
('Gomti Nightliner',    'Delhi',      'Lucknow',    '21:30:00', '06:00:00', 36),
('Awadh Express',       'Lucknow',    'Delhi',      '22:00:00', '06:30:00', 40),
('Doon Valley AC',      'Delhi',      'Dehradun',   '05:30:00', '11:30:00', 35),
('Mussoorie Express',   'Dehradun',   'Delhi',      '15:00:00', '21:00:00', 35),
('Heritage Link',       'Jaipur',     'Agra',       '09:00:00', '13:30:00', 40),

-- West India corridors
('Sahyadri Express',    'Mumbai',     'Pune',       '06:00:00', '09:30:00', 45),
('Deccan Queen Volvo',  'Mumbai',     'Pune',       '14:00:00', '17:30:00', 40),
('Shivneri Classic',    'Mumbai',     'Pune',       '19:00:00', '22:30:00', 45),
('Expressway Cruiser',  'Pune',       'Mumbai',     '07:30:00', '11:00:00', 45),
('Western Star AC',     'Pune',       'Mumbai',     '17:30:00', '21:00:00', 40),
('Godavari Travels',    'Mumbai',     'Nashik',     '08:00:00', '12:00:00', 40),
('Vineyard Express',    'Nashik',     'Mumbai',     '15:30:00', '19:30:00', 40),
('Diamond City Volvo',  'Mumbai',     'Surat',      '07:00:00', '12:30:00', 38),
('Tapi Express',        'Surat',      'Mumbai',     '22:30:00', '04:00:00', 38),
('Sabarmati Express',   'Ahmedabad',  'Vadodara',   '08:00:00', '10:15:00', 50),
('Baroda Shuttle AC',   'Vadodara',   'Ahmedabad',  '17:00:00', '19:15:00', 50),

-- South India corridors
('Cauvery Express',     'Bengaluru',  'Mysuru',     '06:45:00', '09:45:00', 45),
('Palace City Volvo',   'Bengaluru',  'Mysuru',     '16:30:00', '19:30:00', 40),
('Wodeyar Travels',     'Mysuru',     'Bengaluru',  '07:15:00', '10:15:00', 45),
('Coromandel Volvo',    'Bengaluru',  'Chennai',    '06:00:00', '12:30:00', 40),
('Marina Nightliner',   'Bengaluru',  'Chennai',    '22:15:00', '05:00:00', 36),
('Southern Star AC',    'Chennai',    'Bengaluru',  '07:00:00', '13:30:00', 40),
('Bay Express Sleeper', 'Chennai',    'Bengaluru',  '22:30:00', '05:15:00', 34),
('Charminar Volvo',     'Bengaluru',  'Hyderabad',  '21:00:00', '06:30:00', 36),
('Deccan Sleeper',      'Hyderabad',  'Bengaluru',  '21:30:00', '07:00:00', 36),
('Nizami Express',      'Hyderabad',  'Bengaluru',  '08:00:00', '17:30:00', 42),
('Nilgiri Cruiser',     'Chennai',    'Coimbatore', '21:45:00', '06:15:00', 36),
('Krishna Express',     'Hyderabad',  'Vijayawada', '07:30:00', '13:00:00', 44);
