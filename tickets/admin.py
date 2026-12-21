from django.contrib import admin
from .models import (
    Cinema,
    Hall,
    Movie,
    Seat,
    Session,
    Booking,
    BookingHistory
)

# Кинотеатры
@admin.register(Cinema)
class CinemaAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "address")
    search_fields = ("name", "address")

#Залы
@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "cinema", "capacity")
    list_filter = ("cinema",)
    search_fields = ("name", "cinema__name")

#Места
@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ("id", "hall", "row", "number")
    list_filter = ("hall", "hall__cinema")
    search_fields = ("hall__name", "hall__cinema__name")
    ordering = ("hall", "row", "number")

#Фильмы
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("id", "title")
    search_fields = ("title", "description")

#Сеансы
@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):

    # Какие столбцы отображаются в списке сеансов.
    list_display = ("id", "movie", "hall", "start_time", "base_price")

    # Фильтры справа в админке.
    list_filter = ("movie", "hall", "start_time")

    # Поиск по названию фильма и зала.
    search_fields = ("movie__title", "hall__name")

    # Навигация по датам.
    date_hierarchy = "start_time"


#Бронирования
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "session", "seat", "price", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("user__username", "session__movie__title")
    readonly_fields = ("created_at",)

#История бронирования
@admin.register(BookingHistory)
class BookingHistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "booking", "old_status", "new_status", "changed_at")
    list_filter = ("old_status", "new_status", "changed_at")
    search_fields = ("booking__user__username", "booking__session__movie__title")
    readonly_fields = ("booking", "old_status", "new_status", "changed_at")
    
    def has_add_permission(self, request):
        # Запрещаем вручную создавать записи истории.
        return False

    def has_change_permission(self, request, obj=None):
        # Запрещаем редактирование истории.
        return False

    def has_delete_permission(self, request, obj=None):
        # Запрещаем удаление истории через админку.
        return False

