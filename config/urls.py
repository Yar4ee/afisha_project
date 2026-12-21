from django.contrib import admin
from django.urls import path

from tickets import views


urlpatterns = [
    #админка 
    path("admin/", admin.site.urls),

    #Главная страница с каталогом
    path("", views.index, name="home"),

    #Страница фильма
    path("movie/<int:movie_id>/", views.movie_detail, name="movie"),

    #Выбор места на конкретный сеанс
    path("seats/<int:session_id>/", views.seat_selection, name="seats"),

    #Оформление конкретного бронирования
    path("checkout/<int:booking_id>/", views.checkout, name="checkout"),

    #регистрация
    path("register/", views.register, name="register"),

    #авторизацимя
    path("login/", views.login_view, name="login"),

    #Выход из аккаунта
    path("logout/", views.logout_view, name="logout"),

    #Личный кабинет
    path("profile/", views.profile, name="profile"),
]







# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', views.index, name='home'), #рендер через функцию в views
#     path('movie/<int:movie_id>/', views.movie_detail, name='movie'),
#     path('seats/', TemplateView.as_view(template_name='seat_selection.html'), name='seats'),
#     path('checkout/', TemplateView.as_view(template_name='checkout.html'), name='checkout'),
#     path('profile/', TemplateView.as_view(template_name='profile.html'), name='profile'),
#     path('login/', TemplateView.as_view(template_name='login.html'), name='login'),
# ]
