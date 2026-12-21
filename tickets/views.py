# Функции для работы с HTTP-запросами и HTML-страницами.
from django.shortcuts import render, get_object_or_404, redirect

# Декоратор, который ограничивает доступ незарегистрированным пользователям.
from django.contrib.auth.decorators import login_required

# Функции авторизации и выхода из аккаунта.
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm

# Системные сообщения для пользователя.
from django.contrib import messages

# Атомарные транзакции и обработка ошибок базы данных.
from django.db import transaction, IntegrityError

# Модели нашего приложения.
from .models import Movie, Session, Booking, BookingHistory

# Созданные нами формы.
from .forms import RegistrationForm, BookingForm


# Главная страница
def index(request):
    # Отображает все фильмы
    movies = Movie.objects.all()

    return render(request, "index.html", {"movies": movies})


#Страница фильма
def movie_detail(request, movie_id):
    # отображает инфу о фильме и его сеансах
    movie = get_object_or_404(Movie, id=movie_id)

    sessions = movie.sessions.select_related(
        "hall", "hall__cinema"
    ).order_by("start_time")

    return render(request, "movie_detail.html", {
        "movie": movie,
        "sessions": sessions
    })


# Выбор места
@login_required
def seat_selection(request, session_id):
    session = get_object_or_404(Session.objects.select_related("movie", "hall"),id=session_id)

    if request.method == "POST":
        #передача в форму данных пользоватля и конкретный сеанс
        form = BookingForm(
            request.POST,
            session=session
        )

        if form.is_valid():
            seat = form.cleaned_data["seat"]

            try:
                with transaction.atomic():
                    booking = Booking.objects.create(
                        user=request.user,
                        session=session,
                        seat=seat,
                        price=session.base_price
                    )

                    # BookingHistory.objects.create(
                    #     booking=booking,
                    #     old_status="",
                    #     new_status=Booking.Status.RESERVED
                    # )

                messages.success(
                    request, "Место успешно забронировано"
                )

                return redirect(
                    "checkout", booking_id=booking.id
                )
            
            except IntegrityError:
                messages.error(request, "Это место уже занято. Выберите другое")
                return redirect(
                    "seats", session_id=session.id
                )
    else:
        form = BookingForm(session=session)
    return render(request, "seat_selection.html", {
        "session": session,
        "form": form
    })

#создание имитации опалаты
@login_required
def checkout(request, booking_id):
    #Показывает информацию о бронировании и имитирует оплату

    booking = get_object_or_404(Booking.objects.select_related(
        "session__movie",
        "session__hall",
        "seat"
    ), id=booking_id, user=request.user)

    if request.method == "POST":
        if booking.status == Booking.Status.RESERVED:
            with transaction.atomic():
                booking.status = Booking.Status.PAID
                booking.save(update_fields=["status"])

                # BookingHistory.objects.create(
                #     booking=booking,
                #     old_status=Booking.Status.RESERVED,
                #     new_status=Booking.Status.PAID
                # )

            messages.success(
                request, "Оплата прошла успешно. Билет оформляется"
            )
        else:
            messages.info(request, "Это бронирование уже обработано")
        return redirect("checkout", booking_id=booking.id)
    return render(request, "checkout.html", {"booking": booking})

#Регистрация
def register(request):
    #регистрирует нового пользователя
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)

            messages.success(request, "Регистрация прошла успешно")
            return redirect("home")
    else:
        form=RegistrationForm
    return render(request, "register.html", {"form": form})

#Авторизация
def login_view(request):
    #Выполняет вход в существующего пользователя
    if request.method == "POST":

        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():

            user = form.get_user()
            login(request, user)

            messages.success(request, "Вы успешно вошли в аккаунт")
            return redirect("home")

    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

#Выход из аккаунта
def logout_view(request):
    #Завершает сессию пользователя
    if request.method == "POST":
        logout(request)

        messages.success(request, "Вы вышли из аккаунта")
    return redirect("home")

#Личный кабинет
@login_required
def profile(request):
    #Показывает инфу о пользователе и его бронях
    bookings = Booking.objects.filter(user=request.user).select_related(
        "session__movie",
        "session__hall",
        "seat"
    ).order_by("-created_at")

    return render(request, "profile.html", {"bookings": bookings})