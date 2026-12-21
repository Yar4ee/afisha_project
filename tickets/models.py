from django.db import models
from django.contrib.auth.models import User

#Сущность кинотеатр
class Cinema(models.Model):
    #название кинотеатра
    name = models.CharField(max_length=150, verbose_name="Название")
    address = models.CharField(max_length=255, verbose_name="Адрес")

    def __str__(self):
        return self.name

#Сущность Зал
class Hall(models.Model):
    #один кинотеатр - много залов
    cinema = models.ForeignKey(
        Cinema, 
        on_delete=models.CASCADE,
        related_name="halls",
        verbose_name="Кинотеатр"
    )

    name = models.CharField(max_length=50, verbose_name="Название зала")
    capacity = models.PositiveBigIntegerField(verbose_name="Вместимость")

    def __srt__(self):
        return f"{self.cinema.name} - {self.name}"

#Сущность место
class Seat(models.Model):
    #каждое место относится конкретно к одному залу
    hall = models.ForeignKey(
        Hall,
        on_delete= models.CASCADE,
        related_name="seats",
        verbose_name="Зал"
    )

    row = models.PositiveIntegerField(verbose_name="Ряд")
    number = models.PositiveIntegerField(verbose_name="Номер места")

    class Meta:
        #Нельзя создать 2 одинаковых места в одном зале
        constraints = [
            models.UniqueConstraint(
                fields=["hall", "row", "number"],
                name="unique_seat_in_hall"
            )
        ]

    def __str__(self):
        return f"{self.row} ряд, место {self.number}"

# сущность Фильм
class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    descriiption = models.TextField(verbose_name="Описание")
    poster_url = models.URLField(blank=True, null=True, verbose_name="Ссылка на постер")

    def __str__(self):
        return self.title

# Сущность сеанс
class Session(models.Model):
    # Связь один ко многим
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='sessions', verbose_name="Фильм")
    hall = models.ForeignKey(Hall, on_delete=models.PROTECT, related_name="sessions", verbose_name="Зал")
    start_time = models.DateTimeField(verbose_name="Время начала")
    base_price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Базовая цена")

    def __str__(self):
        return f"{self.movie.title} - {self.start_time}"

#Сущность бронирование
class Booking(models.Model):
    #Состояния бронирования
    class Status(models.TextChoices):
        RESERVED = "reserved", "Забронировано"
        PAID = "paid", "Оплачено"
        CANCELLED = "cancelled", "Отменено"

    #Пользователь который оформил бронь
    user = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="bookings",
        verbose_name="Пользователь"
    )

    #Сеанс на который оформлен билет
    session = models.ForeignKey(
        Session,
        on_delete=models.PROTECT,
        related_name="bookings",
        verbose_name="Сеанс"
    )

    #Выбор места
    seat = models.ForeignKey(
        Seat,
        on_delete=models.PROTECT,
        related_name="bookings",
        verbose_name="Сеанс"
    )

    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Стоимость")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.RESERVED, verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["session", "seat"],
                name="uniqie_seat_per_session"
            ),

            #стоимость неотрицательная
            models.CheckConstraint(
                check=models.Q(price__gte=0),
                name="booking_price_nonnegative"
            )
        ]

        #новые брони сначала сверху
        ordering = ["-created_at"]

    def __str__(self):
        return(
            f"Бронь #{self.id}: "
            f"{self.session.movie.title}, "
            f"{self.seat}"
        )

#Сущность история бронирований
class BookingHistory(models.Model):

    # Бронирование, изменение которого записывается.
    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name="history",
        verbose_name="Бронирование"
    )

    # Старый статус.
    old_status = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Предыдущий статус"
    )

    # Новый статус.
    new_status = models.CharField(
        max_length=20,
        verbose_name="Новый статус"
    )

    # Время изменения.
    changed_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата изменения"
    )

    def __str__(self):
        return f"Изменение бронирования #{self.booking_id}"