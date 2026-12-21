-- Индекс для поиска сеансов конкретного фильма с сортировкой по времени начала.
CREATE INDEX IF NOT EXISTS idx_session_movie_start_time
ON tickets_session (movie_id, start_time);

-- Индекс для поиска бронирований конкретного пользователя с сортировкой от новых к старым.
CREATE INDEX IF NOT EXISTS idx_booking_user_created_at
ON tickets_booking (user_id, created_at DESC);