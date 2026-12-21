
-- TRIGGER 1. Запись истории при создании бронирования
DROP TRIGGER IF EXISTS trg_booking_insert_history;

CREATE TRIGGER trg_booking_insert_history
AFTER INSERT ON tickets_booking
FOR EACH ROW
BEGIN
    INSERT INTO tickets_bookinghistory (
        booking_id,
        old_status,
        new_status,
        changed_at
    )
    VALUES (
        NEW.id,
        '',
        NEW.status,
        datetime('now')
    );
END;;

-- TRIGGER 2. Запись истории при изменении статуса
DROP TRIGGER IF EXISTS trg_booking_status_history;

CREATE TRIGGER trg_booking_status_history
AFTER UPDATE OF status ON tickets_booking
FOR EACH ROW
WHEN OLD.status != NEW.status
BEGIN
    INSERT INTO tickets_bookinghistory (
        booking_id,
        old_status,
        new_status,
        changed_at
    )
    VALUES (
        NEW.id,
        OLD.status,
        NEW.status,
        datetime('now')
    );
END;;
