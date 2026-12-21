-- 1. Проверка внешних ключей
PRAGMA foreign_key_check;

-- 2. Проверка уникальности мест в залах
SELECT
    hall_id,
    row,
    number,
    COUNT(*) AS duplicates
FROM tickets_seat
GROUP BY hall_id, row, number
HAVING COUNT(*) > 1;

-- 3. Проверка повторных бронирований одного места на сеанс
SELECT
    session_id,
    seat_id,
    COUNT(*) AS duplicates
FROM tickets_booking
GROUP BY session_id, seat_id
HAVING COUNT(*) > 1;

-- 4. Проверка отрицательной стоимости билетов
SELECT *
FROM tickets_booking
WHERE price < 0;

-- 5. Проверка бронирований с некорректными статусами
SELECT *
FROM tickets_booking
WHERE status NOT IN ('reserved', 'paid', 'cancelled');

-- 6. Проверка соответствия места залу сеанса
SELECT
    b.id AS booking_id,
    b.session_id,
    b.seat_id,
    s.hall_id AS session_hall_id,
    st.hall_id AS seat_hall_id
FROM tickets_booking AS b
JOIN tickets_session AS s ON b.session_id = s.id
JOIN tickets_seat AS st ON b.seat_id = st.id
WHERE s.hall_id != st.hall_id;