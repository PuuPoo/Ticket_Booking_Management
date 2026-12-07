-- Dummy data for the MySQL schema 




-- ScreenType
insert into Screen_Type (theatreScreenName, priceMultiplier) values
    ('Standard',     1.00),
    ('IMAX',         1.50),
    ('4DX',          1.25),
    ('SATIN',        1.80);





-- Theatre
insert into Theatre (theatreName, address, openTime, closeTime) values
    ('CGV',                  'Central Park Mall',                '10:00:00', '23:30:00'),
    ('CGV',                  'Grand Indonesia Mall',             '10:00:00', '23:00:00'),
    ('XXI',                  'Lippo Mall Puri',                  '10:00:00', '00:00:00');





-- Studio
insert into Studio (theatreID, screenTypeID, seatCapacity) values
    (1,      1,      120),
    (1,      2,      200),
    (2,      3,      90),
    (2,      1,      80),
    (3,      1,      100),
    (3,      4,      40);


-- Movie




insert into Movie (title, genre, duration, rating, basePrice, showing, description, posterPath, bannerPath) values
    ('Parasite',                           'Thriller',   '02:12:00', 'R',     6.00, True,  'A struggling family schemes to infiltrate a wealthy household one job at a time. Beneath their sudden fortune lurks a dark secret that shatters both families.',                                                        '/static/moviePosters/ParasitePoster.webp',      '/static/movieBanners/ParasiteBanner.webp'),
    ('Forrest Gump',                       'Drama',      '02:22:00', 'PG-13', 7.50, True,  'A kind-hearted man with a low IQ unwittingly shapes and witnesses decades of American history. Through love, loss, and perseverance, his simple life leaves a lasting mark on everyone he meets.',                      '/static/moviePosters/ForestGumpPoster.webp',    '/static/movieBanners/ForestGumpBanner.webp'),
    ('Interstellar',                       'Sci-Fi',     '02:49:00', 'PG-13', 8.00, True,  'As Earth faces environmental collapse, a former pilot joins a crew traveling through a wormhole to find a new home for humanity. Time and gravity test their resolve across light-years.',                              '/static/moviePosters/InterstellarPoster.webp',  '/static/movieBanners/InterstellarBanner.webp'),
    ('Home Alone',                         'Comedy',     '01:43:00', 'PG',    7.50, True,  'Accidentally left behind when his family flies to Paris for the holidays, eight-year-old Kevin defends his house from two bumbling burglars. Booby traps and slapstick chaos turn the home into a battleground.',       '/static/moviePosters/HomeAlonePoster.webp',     '/static/movieBanners/HomeAloneBanner.webp'),
    ('Get Out',                            'Horror',     '01:44:00', 'R',     6.50, True,  'A young Black photographer visits his white girlfriend''s secluded family estate for the weekend. What starts as awkward hospitality soon unravels into a terrifying conspiracy.',                                      '/static/moviePosters/GetOutPoster.webp',        '/static/movieBanners/GetOutBanner.webp'),
    ('Toy Story',                          'Animation',  '01:21:00', 'G',     8.50, True,  'A classic pull-string cowboy doll feels threatened when a flashy space ranger arrives as Andy''s new favorite toy. Rivalries turn into friendship when both get lost outside the house.',                               '/static/moviePosters/ToyStoryPoster.webp',      '/static/movieBanners/ToyStoryBanner.webp'),
    ('Dune: Part Two',                     'Sci-Fi',     '02:46:00', 'PG-13', 9.00, True,  'Paul Atreides unites with Chani and the Fremen on Arrakis while seeking revenge against those who destroyed his family. He must choose between the love of his life and a fateful war.',                                '/static/moviePosters/Dune2Poster.webp',         '/static/movieBanners/Dune2Banner.webp'),
    ('The Dark Knight',                    'Action',     '02:32:00', 'PG-13', 8.00, True,  'Batman, Lieutenant Gordon, and District Attorney Harvey Dent push Gotham''s criminal underworld to the brink. Their alliance is tested by the Joker, a chaotic mastermind bent on proving no one is incorruptible.',    '/static/moviePosters/TheDarkKnightPoster.webp', '/static/movieBanners/TheDarkKnightBanner.webp'),
    ('Spirited Away',                      'Animation',  '02:05:00', 'PG',    7.50, True,  'While moving to a new neighborhood, ten-year-old Chihiro wanders into a spirit world where her parents are turned into pigs. To rescue them and return home, she must take a job at a bathhouse for spirits.',          '/static/moviePosters/SpiritedAwayPoster.webp',  '/static/movieBanners/SpiritedAwayBanner.webp'),
    ('Oppenheimer',                        'Biography',  '03:00:00', 'R',     9.00, True,  'Physicist J. Robert Oppenheimer leads the Manhattan Project to build the first atomic bomb during World War II. His scientific triumph soon collides with intense political scrutiny and moral weight.',                '/static/moviePosters/OppenheimerPoster.webp',   '/static/movieBanners/OppenheimerBanner.webp'),
    ('La La Land',                         'Romance',    '02:08:00', 'PG-13', 7.00, True,  'An aspiring actress and a dedicated jazz pianist cross paths while chasing their dreams in Los Angeles. Their romance flourishes as ambition pulls them toward life-changing choices.',                                 '/static/moviePosters/LaLaLandPoster.webp',      '/static/movieBanners/LaLaLandBanner.webp'),
    ('Knives Out',                         'Mystery',    '02:10:00', 'PG-13', 7.50, True,  'After a wealthy crime novelist dies mysteriously right after his 85th birthday party, a sharp detective investigates his dysfunctional family. Every relative has a motive, and every alibi has cracks.',               '/static/moviePosters/KnivesOutPoster.webp',     '/static/movieBanners/KnivesOutBanner.webp'),

    ('Dune: Part Three',                   'Sci-Fi',     '02:40:00', 'PG-13', 9.50, False, 'The saga across Arrakis continues as the consequences of imperial rule and prophecy reshape the empire. Loyalties and power balances shift in a high-stakes new chapter.',                                              '/static/moviePosters/Dune3Poster.webp',         NULL),
    ('The Batman: Part II',                'Action',     '02:35:00', 'PG-13', 9.00, False, 'Gotham faces a fresh wave of corruption and danger as the Dark Knight uncovers deeper rot in the city. Every lead pulls him closer to a personal reckoning.',                                                           '/static/moviePosters/Batman2Poster.webp',       NULL),
    ('Spider-Man: Beyond the Spider-Verse', 'Animation', '02:20:00', 'PG',    8.50, False, 'Miles Morales fights to chart his own destiny across the multiverse after being branded an anomaly. Allies and adversaries collide in a race to save everyone he loves.',                                               '/static/moviePosters/SpidermanPoster.webp',     NULL),
    ('Shrek 5',                            'Comedy',     '01:38:00', 'PG',    8.00, False, 'Shrek and his fairy-tale family return for a new adventure filled with humor, heart, and unexpected twists. Familiar faces and new characters bring fresh mischief to Far Far Away.',                                   '/static/moviePosters/Shrek5Poster.webp',        NULL),
    ('Avengers: Secret Wars',              'Action',     '02:45:00', 'PG-13', 9.50, False, 'Heroes from across colliding realities unite in an all-out battle to save the multiverse. Survival demands unprecedented alliances when worlds begin to unravel.',                                                      '/static/moviePosters/AvengersSWPoster.webp',    NULL);



-- Showtime
insert into Showtime (movieID, studioID, startTime, endTime) values
    (1,      1,      '2026-11-28 18:00:00',      '2026-11-28 20:12:00'),
    (3,      2,      '2026-11-28 19:00:00',      '2026-11-28 21:49:00'),
    (4,      3,      '2026-11-28 20:00:00',      '2026-11-28 21:43:00'),
    (6,      4,      '2026-11-29 14:00:00',      '2026-11-29 15:21:00'),
    (5,      5,      '2026-11-29 21:00:00',      '2026-11-29 22:44:00'),
    (2,      6,      '2026-11-29 17:30:00',      '2026-11-29 19:52:00'),
    (3,      2,      '2026-11-30 20:00:00',      '2026-11-30 22:49:00'),
    (1,      1,      '2026-11-30 16:00:00',      '2026-11-30 18:12:00');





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





-- Ticket
insert into Ticket (customerID, showtimeID, seatNumber) values
    (1,      1,      'A1'),
    (1,      1,      'A2'),
    (2,      2,      'F10'),
    (3,      2,      'F11'),
    (3,      3,      'C5'),
    (4,      4,      'B3'),
    (5,      4,      'B4'),
    (5,      4,      'B5'),
    (6,      5,      'D7'),
    (7,      6,      'V2'),
    (7,      6,      'V3'),
    (8,      7,      'H12'),
    (2,      8,      'E6'),
    (4,      1,      'A3'),
    (6,      3,      'C6');





-- Concession_Type
insert into Concession_Type (concessionName, price) values
    ('Small Popcorn',        5.50),
    ('Large Popcorn',        7.50),
    ('Soft Drink',           4.50),
    ('Nachos',               6.00),
    ('Candy',                3.50),
    ('Hot Dog',              6.50);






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
    (15,     13.13,      'Debit Card',       'Refunded',     '2026-11-22 17:00:00',      '2026-11-22 16:59:00',      '2026-11-23 10:00:00');
