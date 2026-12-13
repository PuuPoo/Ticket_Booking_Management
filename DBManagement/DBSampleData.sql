-- Dummy data for the MySQL schema 




-- ScreenType
insert into Screen_Type (theatreScreenName, priceMultiplier) values
    ('Standard',     1.00),
    ('IMAX',         1.50),
    ('4DX',          1.25),
    ('SATIN',        1.80),
    ('Dolby Atmos',  1.45),
    ('ScreenX',      1.40),
    ('VIP / Premiere', 2.20),
    ('Gold Class',   2.50),
    ('Velvet',       2.00);






-- Theatre
insert into Theatre (theatreName, address, openTime, closeTime) values
    ('CGV',                  'Central Park Mall',                '10:00:00', '23:30:00'),
    ('CGV',                  'Grand Indonesia Mall',             '10:00:00', '23:00:00'),
    ('XXI',                  'Lippo Mall Puri',                  '10:00:00', '00:00:00'),
    ('XXI',                  'Plaza Senayan',                    '10:00:00', '23:00:00'),
    ('XXI',                  'Kota Kasablanka',                  '10:00:00', '23:30:00'),
    ('Cinepolis',            'Senayan Park',                     '10:00:00', '22:30:00'),
    ('Cinepolis',            'Mall of Indonesia',                '10:00:00', '23:00:00'),
    ('CGV',                  'AEON Mall Tanjung Barat',          '10:00:00', '22:30:00'),
    ('XXI',                  'Pondok Indah Mall 2',              '10:00:00', '23:30:00'),
    ('Cinepolis',            'Pejaten Village',                  '10:00:00', '22:30:00');





-- Studio
insert into Studio (theatreID, screenTypeID, seatCapacity) values
    (1,      1,      150),
    (1,      2,      150),
    (1,      6,      150),
    (2,      3,      150),
    (2,      1,      150),
    (2,      5,      150),
    (3,      1,      150),
    (3,      4,      150),
    (3,      7,      150),
    (4,      1,      150),
    (4,      2,      150),
    (4,      8,      150),
    (5,      1,      150),
    (5,      5,      150),
    (5,      9,      150),
    (6,      1,      150),
    (6,      3,      150),
    (7,      1,      150),
    (7,      6,      150),
    (8,      1,      150),
    (8,      3,      150),
    (9,      1,      150),
    (9,      2,      150),
    (9,      7,      150),
    (10,     1,      150),
    (10,     9,      150);


-- Movie
insert into Movie (title, genre, duration, rating, basePrice, showing, description, posterPath, bannerPath) values
    ('Parasite',                           'Thriller',   '02:12:00', 'R',     50000, True,  'A struggling family schemes to infiltrate a wealthy household one job at a time. Beneath their sudden fortune lurks a dark secret that shatters both families.',                                                        '/static/moviePosters/ParasitePoster.webp',      '/static/movieBanners/ParasiteBanner.webp'),
    ('Forrest Gump',                       'Drama',      '02:22:00', 'PG-13', 55000, True,  'A kind-hearted man with a low IQ unwittingly shapes and witnesses decades of American history. Through love, loss, and perseverance, his simple life leaves a lasting mark on everyone he meets.',                      '/static/moviePosters/ForestGumpPoster.webp',    '/static/movieBanners/ForestGumpBanner.webp'),
    ('Interstellar',                       'Sci-Fi',     '02:49:00', 'PG-13', 65000, True,  'As Earth faces environmental collapse, a former pilot joins a crew traveling through a wormhole to find a new home for humanity. Time and gravity test their resolve across light-years.',                              '/static/moviePosters/InterstellarPoster.webp',  '/static/movieBanners/InterstellarBanner.webp'),
    ('Home Alone',                         'Comedy',     '01:43:00', 'PG',    50000, True,  'Accidentally left behind when his family flies to Paris for the holidays, eight-year-old Kevin defends his house from two bumbling burglars. Booby traps and slapstick chaos turn the home into a battleground.',       '/static/moviePosters/HomeAlonePoster.webp',     '/static/movieBanners/HomeAloneBanner.webp'),
    ('Get Out',                            'Horror',     '01:44:00', 'R',     50000, True,  'A young Black photographer visits his white girlfriend''s secluded family estate for the weekend. What starts as awkward hospitality soon unravels into a terrifying conspiracy.',                                      '/static/moviePosters/GetOutPoster.webp',        '/static/movieBanners/GetOutBanner.webp'),
    ('Toy Story',                          'Animation',  '01:21:00', 'G',     55000, True,  'A classic pull-string cowboy doll feels threatened when a flashy space ranger arrives as Andy''s new favorite toy. Rivalries turn into friendship when both get lost outside the house.',                               '/static/moviePosters/ToyStoryPoster.webp',      '/static/movieBanners/ToyStoryBanner.webp'),
    ('Dune: Part Two',                     'Sci-Fi',     '02:46:00', 'PG-13', 65000, True,  'Paul Atreides unites with Chani and the Fremen on Arrakis while seeking revenge against those who destroyed his family. He must choose between the love of his life and a fateful war.',                                '/static/moviePosters/Dune2Poster.webp',         '/static/movieBanners/Dune2Banner.webp'),
    ('The Dark Knight',                    'Action',     '02:32:00', 'PG-13', 60000, True,  'Batman, Lieutenant Gordon, and District Attorney Harvey Dent push Gotham''s criminal underworld to the brink. Their alliance is tested by the Joker, a chaotic mastermind bent on proving no one is incorruptible.',    '/static/moviePosters/TheDarkKnightPoster.webp', '/static/movieBanners/TheDarkKnightBanner.webp'),
    ('Spirited Away',                      'Animation',  '02:05:00', 'PG',    55000, True,  'While moving to a new neighborhood, ten-year-old Chihiro wanders into a spirit world where her parents are turned into pigs. To rescue them and return home, she must take a job at a bathhouse for spirits.',          '/static/moviePosters/SpiritedAwayPoster.webp',  '/static/movieBanners/SpiritedAwayBanner.webp'),
    ('Oppenheimer',                        'Biography',  '03:00:00', 'R',     65000, True,  'Physicist J. Robert Oppenheimer leads the Manhattan Project to build the first atomic bomb during World War II. His scientific triumph soon collides with intense political scrutiny and moral weight.',                '/static/moviePosters/OppenheimerPoster.webp',   '/static/movieBanners/OppenheimerBanner.webp'),
    ('La La Land',                         'Romance',    '02:08:00', 'PG-13', 55000, True,  'An aspiring actress and a dedicated jazz pianist cross paths while chasing their dreams in Los Angeles. Their romance flourishes as ambition pulls them toward life-changing choices.',                                 '/static/moviePosters/LaLaLandPoster.webp',      '/static/movieBanners/LaLaLandBanner.webp'),
    ('Knives Out',                         'Mystery',    '02:10:00', 'PG-13', 55000, True,  'After a wealthy crime novelist dies mysteriously right after his 85th birthday party, a sharp detective investigates his dysfunctional family. Every relative has a motive, and every alibi has cracks.',               '/static/moviePosters/KnivesOutPoster.webp',     '/static/movieBanners/KnivesOutBanner.webp'),

    ('Dune: Part Three',                   'Sci-Fi',     '02:40:00', 'PG-13', 70000, False, 'The saga across Arrakis continues as the consequences of imperial rule and prophecy reshape the empire. Loyalties and power balances shift in a high-stakes new chapter.',                                              '/static/moviePosters/Dune3Poster.webp',         '/static/movieBanners/Dune3Banner.webp'),
    ('The Batman: Part II',                'Action',     '02:35:00', 'PG-13', 65000, False, 'Gotham faces a fresh wave of corruption and danger as the Dark Knight uncovers deeper rot in the city. Every lead pulls him closer to a personal reckoning.',                                                           '/static/moviePosters/Batman2Poster.webp',       '/static/movieBanners/Batman2Banner.webp'),
    ('Spider-Man: Beyond the Spider-Verse', 'Animation', '02:20:00', 'PG',    60000, False, 'Miles Morales fights to chart his own destiny across the multiverse after being branded an anomaly. Allies and adversaries collide in a race to save everyone he loves.',                                               '/static/moviePosters/SpidermanPoster.webp',     '/static/movieBanners/SpidermanBanner.webp'),
    ('Shrek 5',                            'Comedy',     '01:38:00', 'PG',    55000, False, 'Shrek and his fairy-tale family return for a new adventure filled with humor, heart, and unexpected twists. Familiar faces and new characters bring fresh mischief to Far Far Away.',                                   '/static/moviePosters/Shrek5Poster.webp',        '/static/movieBanners/Shrek5Banner.webp'),
    ('Avengers: Secret Wars',              'Action',     '02:45:00', 'PG-13', 70000, False, 'Heroes from across colliding realities unite in an all-out battle to save the multiverse. Survival demands unprecedented alliances when worlds begin to unravel.',                                                      '/static/moviePosters/AvengersSWPoster.webp',    '/static/movieBanners/AvengersSWBanner.webp');




-- Customer
insert into Customer (customerName, email, password) values 
    ('Alice Johnson',        'alice.johnson@gmail.com',     "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A"),
    ('Ben Carter',           'ben.carter@gmail.com',        "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A"),
    ('Chloe Nguyen',         'chloe.nguyen@gmail.com',      "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A"),
    ('Daniel Smith',         'daniel.smith@gmail.com',      "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A"),
    ('Emma Wilson',          'emma.wilson@gmail.com',       "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A"),
    ('Farid Rahman',         'farid.rahman@gmail.com',      "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A"),
    ('Grace Lee',            'grace.lee@gmail.com',         "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A"),
    ('Henry Brown',          'henry.brown@gmail.com',       "$argon2id$v=19$m=65536,t=3,p=4$St0ElKuYou4/2wKWtMPrUg$FXCzEQuOKAy7DKaK/8xO7QOYGpLIbjsWHae8tZj1i2A");





-- Showtime
insert into Showtime (movieID, studioID, startTime, endTime) values
    -- Theatre 1 (CGV - Central Park Mall): studioIDs 1, 2, 3
    (1,      1,      '2026-11-28 18:00:00',      '2026-11-28 20:12:00'),
    (3,      2,      '2026-11-28 19:00:00',      '2026-11-28 21:49:00'),
    (7,      3,      '2026-11-28 16:30:00',      '2026-11-28 19:16:00'),
    (1,      1,      '2026-11-30 16:00:00',      '2026-11-30 18:12:00'),
    (8,      2,      '2026-11-30 18:30:00',      '2026-11-30 21:02:00'),

    -- Theatre 2 (CGV - Grand Indonesia Mall): studioIDs 4, 5, 6
    (6,      4,      '2026-11-29 14:00:00',      '2026-11-29 15:21:00'),
    (5,      5,      '2026-11-29 21:00:00',      '2026-11-29 22:44:00'),
    (10,     6,      '2026-11-29 16:00:00',      '2026-11-29 19:00:00'),
    (11,     4,      '2026-11-30 19:00:00',      '2026-11-30 21:08:00'),

    -- Theatre 3 (XXI - Lippo Mall Puri): studioIDs 7, 8, 9
    (4,      7,      '2026-11-28 20:00:00',      '2026-11-28 21:43:00'),
    (2,      8,      '2026-11-28 17:00:00',      '2026-11-28 19:22:00'),
    (12,     9,      '2026-11-29 18:00:00',      '2026-11-29 20:10:00'),
    (9,      7,      '2026-11-30 14:30:00',      '2026-11-30 16:35:00'),

    -- Theatre 4 (XXI - Plaza Senayan): studioIDs 10, 11, 12
    (7,      10,     '2026-11-28 15:00:00',      '2026-11-28 17:46:00'),
    (10,     11,     '2026-11-28 18:15:00',      '2026-11-28 21:15:00'),
    (1,      12,     '2026-11-29 20:30:00',      '2026-11-29 22:42:00'),

    -- Theatre 5 (XXI - Kota Kasablanka): studioIDs 13, 14, 15
    (8,      13,     '2026-11-28 14:00:00',      '2026-11-28 16:32:00'),
    (3,      14,     '2026-11-28 17:00:00',      '2026-11-28 19:49:00'),
    (11,     15,     '2026-11-29 19:30:00',      '2026-11-29 21:38:00'),

    -- Theatre 6 (Cinepolis - Senayan Park): studioIDs 16, 17
    (4,      16,     '2026-11-28 13:30:00',      '2026-11-28 15:13:00'),
    (6,      17,     '2026-11-28 16:00:00',      '2026-11-28 17:21:00'),
    (12,     16,     '2026-11-29 19:00:00',      '2026-11-29 21:10:00'),

    -- Theatre 7 (Cinepolis - Mall of Indonesia): studioIDs 18, 19
    (2,      18,     '2026-11-28 15:30:00',      '2026-11-28 17:52:00'),
    (7,      19,     '2026-11-28 18:30:00',      '2026-11-28 21:16:00'),
    (5,      18,     '2026-11-30 17:00:00',      '2026-11-30 18:44:00'),

    -- Theatre 8 (CGV - AEON Mall Tanjung Barat): studioIDs 20, 21
    (9,      20,     '2026-11-28 14:30:00',      '2026-11-28 16:35:00'),
    (8,      21,     '2026-11-28 17:15:00',      '2026-11-28 19:47:00'),
    (3,      20,     '2026-11-29 19:15:00',      '2026-11-29 22:04:00'),

    -- Theatre 9 (XXI - Pondok Indah Mall 2): studioIDs 22, 23, 24
    (10,     22,     '2026-11-28 13:00:00',      '2026-11-28 16:00:00'),
    (7,      23,     '2026-11-28 16:30:00',      '2026-11-28 19:16:00'),
    (12,     24,     '2026-11-29 18:30:00',      '2026-11-29 20:40:00'),

    -- Theatre 10 (Cinepolis - Pejaten Village): studioIDs 25, 26
    (6,      25,     '2026-11-28 15:00:00',      '2026-11-28 16:21:00'),
    (11,     26,     '2026-11-28 17:30:00',      '2026-11-28 19:38:00'),
    (1,      25,     '2026-11-30 19:30:00',      '2026-11-30 21:42:00');





-- Showtime_Seat Table data
insert into Showtime_Seat (showtimeID, customerID, seatCode, status, holdExpires) values
    (1, 1, 'E-5',  'BOOKED', '2026-11-28 18:02:00'),
    (1, 1, 'E-6',  'BOOKED', '2026-11-28 18:02:00'),
    (1, 2, 'H-7',  'BOOKED', '2026-11-28 18:05:00'),
    (1, 2, 'H-8',  'BOOKED', '2026-11-28 18:05:00'),
    (2, 3, 'F-3',  'BOOKED', '2026-11-28 19:03:00'),
    (2, 3, 'F-4',  'BOOKED', '2026-11-28 19:03:00'),
    (7, 4, 'A-1',  'BOOKED', '2026-11-30 20:01:00'),
    (7, 4, 'A-2',  'BOOKED', '2026-11-30 20:01:00'),
    (3, 3, 'C-5',  'BOOKED', '2026-11-28 16:40:00'),
    (4, 4, 'B-3',  'BOOKED', '2026-11-28 14:40:00'),
    (4, 5, 'B-4',  'BOOKED', '2026-11-28 14:41:00'),
    (4, 5, 'B-5',  'BOOKED', '2026-11-28 14:41:00'),
    (5, 6, 'D-7',  'BOOKED', '2026-11-28 13:45:00'),
    (6, 7, 'V-2',  'BOOKED', '2026-11-28 13:15:00'),
    (6, 7, 'V-3',  'BOOKED', '2026-11-28 13:15:00'),


    (1, 5, 'E-7',  'HELD',   date_add(now(), interval 2 minute)),
    (8, 6, 'C-6',  'HELD',   date_add(now(), interval 2 minute));







-- Ticket Table
insert into Ticket (customerID, showtimeID, showtimeSeatID) values
    (1, 1, 1),
    (1, 1, 2),
    (2, 1, 3),
    (2, 1, 4),
    (3, 2, 5),
    (3, 2, 6),
    (4, 7, 7),
    (4, 7, 8),
    (3, 3, 9),
    (4, 4, 10),
    (5, 4, 11),
    (5, 4, 12),
    (6, 5, 13),
    (7, 6, 14),
    (7, 6, 15);




-- Concession_Type
insert into Concession_Type (concessionName, price, type) values

    -- Snacks
    ('Small Popcorn',         35000.00, 'SNACK'),
    ('Medium Popcorn',        42000.00, 'SNACK'),
    ('Large Popcorn',         50000.00, 'SNACK'),
    ('Caramel Popcorn',       48000.00, 'SNACK'),
    ('Cheese Popcorn',        48000.00, 'SNACK'),
    ('Nachos',                45000.00, 'SNACK'),
    ('Cheesy Fries',          38000.00, 'SNACK'),
    ('Candy',                 22000.00, 'SNACK'),
    ('Hot Dog',               42000.00, 'SNACK'),
    ('Crispy Chicken Bites',  40000.00, 'SNACK'),

    -- Drinks
    ('Soft Drink',            25000.00, 'DRINK'),
    ('Large Soft Drink',      32000.00, 'DRINK'),
    ('Iced Lemon Tea',        24000.00, 'DRINK'),
    ('Iced Lychee Tea',       26000.00, 'DRINK'),
    ('Mineral Water',         15000.00, 'DRINK'),
    ('Iced Americano',        28000.00, 'DRINK'),

    -- Combos
    ('Solo Popcorn & Soft Drink',                 62000.00,   'COMBO'),
    ('Large Popcorn & Large Soft Drink',          75000.00,   'COMBO'),
    ('Nachos & Soft Drink',                       65000.00,   'COMBO'),
    ('Hot Dog & Soft Drink',                      62000.00,   'COMBO'),
    ('Cheesy Fries & Iced Lemon Tea ',            58000.00,   'COMBO'),
    ('Couple Sharing Popcorn & 2 Soft Drinks',    115000.00,  'COMBO');






-- Concession_Purchase
insert into Concession_Purchase (ticketID, concessionTypeID, quantity) values
    (1,      2,      1),
    (1,      3,      2),
    (3,      2,      1),
    (4,      1,      1),
    (5,      4,      1),
    (6,      5,      2),
    (9,      3,      1),
    (10,     2,      2),
    (12,     6,      1),
    (13,     1,      1);








-- Payment 
insert into Payment (ticketID, price, paymentMethod, paymentStatus, paidAt, createdAt, updatedAt) values
    (1,      28.50,      'Credit Card',      'Completed',    '2026-11-20 10:15:00',      '2026-11-20 10:14:00',      '2026-11-20 10:15:00'),
    (2,      12.00,      'Credit Card',      'Completed',    '2026-11-20 10:15:00',      '2026-11-20 10:14:00',      '2026-11-20 10:15:00'),
    (3,      27.00,      'QRIS',             'Completed',    '2026-11-21 14:30:00',      '2026-11-21 14:29:00',      '2026-11-21 14:30:00'),
    (4,      25.00,      'Debit Card',       'Completed',    '2026-11-21 18:05:00',      '2026-11-21 18:04:00',      '2026-11-21 18:05:00'),
    (5,      19.13,      'Debit Card',       'Completed',    '2026-11-22 09:45:00',      '2026-11-22 09:44:00',      '2026-11-22 09:45:00'),
    (6,      16.50,      'Cash',             'Completed',    '2026-11-22 12:20:00',      '2026-11-22 12:20:00',      '2026-11-22 12:20:00'),
    (7,      9.50,       'Cash',             'Completed',    '2026-11-22 12:20:00',      '2026-11-22 12:20:00',      '2026-11-22 12:20:00'),
    (8,      9.50,       'Credit Card',      'Pending',      null,                       '2026-11-24 08:00:00',      '2026-11-24 08:00:00'),
    (9,      17.00,      'QRIS',             'Completed',    '2026-11-23 16:10:00',      '2026-11-23 16:09:00',      '2026-11-23 16:10:00'),
    (10,     35.70,      'Credit Card',      'Completed',    '2026-11-23 19:55:00',      '2026-11-23 19:54:00',      '2026-11-23 19:55:00'),
    (11,     20.70,      'Credit Card',      'Completed',    '2026-11-23 19:55:00',      '2026-11-23 19:54:00',      '2026-11-23 19:55:00'),
    (12,     26.00,      'Debit Card',       'Completed',    '2026-11-24 09:30:00',      '2026-11-24 09:29:00',      '2026-11-24 09:30:00'),
    (13,     17.50,      'QRIS',             'Completed',    '2026-11-24 11:05:00',      '2026-11-24 11:04:00',      '2026-11-24 11:05:00'),
    (14,     12.00,      'Cash',             'Completed',    '2026-11-24 13:40:00',      '2026-11-24 13:40:00',      '2026-11-24 13:40:00'),
    (15,     13.13,      'Debit Card',       'Completed',    '2026-11-22 17:00:00',      '2026-11-22 16:59:00',      '2026-11-23 10:00:00');
