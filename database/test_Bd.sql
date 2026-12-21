-- 1. Проверка всех кинотеатров и их залов
SELECT
    c.name AS cinema_name,
    c.address,
    h.name AS hall_name,
    h.capacity
FROM tickets_cinema AS c
JOIN tickets_hall AS h
    ON c.id = h.cinema_id;

-- 2. Список фильмов и их сеансов
SELECT
    m.title,
    s.start_time,
    s.base_price,
    h.name AS hall_name,
    c.name AS cinema_name
FROM tickets_movie AS m
JOIN tickets_session AS s
    ON m.id = s.movie_id
JOIN tickets_hall AS h
    ON s.hall_id = h.id
JOIN tickets_cinema AS c
    ON h.cinema_id = c.id
ORDER BY s.start_time;

-- 3. Все бронирования с информацией о пользователях
SELECT *
FROM view_booking_details;

-- 4. Информация о свободных местах
SELECT *
FROM view_session_availability;

-- 5. История изменения бронирований
SELECT
    booking_id,
    old_status,
    new_status,
    changed_at
FROM tickets_bookinghistory
ORDER BY changed_at DESC;