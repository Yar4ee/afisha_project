
-- VIEW 1. Подробная информация о бронированиях
CREATE VIEW IF NOT EXISTS view_booking_details AS
SELECT
    b.id AS booking_id,
    u.username AS username,
    u.email AS email,
    m.title AS movie_title,
    c.name AS cinema_name,
    c.address AS cinema_address,
    h.name AS hall_name,
    s.start_time AS session_time,
    st.row AS seat_row,
    st.number AS seat_number,
    b.price AS ticket_price,
    b.status AS booking_status,
    b.created_at AS booking_created_at
FROM tickets_booking AS b
JOIN auth_user AS u
    ON b.user_id = u.id
JOIN tickets_session AS s
    ON b.session_id = s.id
JOIN tickets_movie AS m
    ON s.movie_id = m.id
JOIN tickets_hall AS h
    ON s.hall_id = h.id
JOIN tickets_cinema AS c
    ON h.cinema_id = c.id
JOIN tickets_seat AS st
    ON b.seat_id = st.id;


-- VIEW 2. Информация о сеансах и свободных местах
CREATE VIEW IF NOT EXISTS view_session_availability AS
SELECT
    s.id AS session_id,
    m.title AS movie_title,
    c.name AS cinema_name,
    h.name AS hall_name,
    s.start_time AS session_time,
    s.base_price AS ticket_price,

    (
        SELECT COUNT(*)
        FROM tickets_seat AS st
        WHERE st.hall_id = s.hall_id
    ) AS total_seats,

    (
        SELECT COUNT(*)
        FROM tickets_booking AS b
        WHERE b.session_id = s.id
    ) AS booked_seats,

    (
        SELECT COUNT(*)
        FROM tickets_seat AS st
        WHERE st.hall_id = s.hall_id
    ) - (
        SELECT COUNT(*)
        FROM tickets_booking AS b
        WHERE b.session_id = s.id
    ) AS available_seats

FROM tickets_session AS s
JOIN tickets_movie AS m
    ON s.movie_id = m.id
JOIN tickets_hall AS h
    ON s.hall_id = h.id
JOIN tickets_cinema AS c
    ON h.cinema_id = c.id;
