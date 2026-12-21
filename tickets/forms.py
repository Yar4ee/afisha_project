from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Booking, Seat

class RegistrationForm(UserCreationForm):
    """
    Форма для регистрации нового пользователя
    форма через UserCreationForm уже содержит:
    username, password1, password2
    """

    #добавляю email
    email = forms.EmailField(
        required=True,
        label="Электронная почта"
    )

    class Meta: 
        model = User
        fields = ("username", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Русские названия полей
        self.fields["username"].label = "Логин"
        self.fields["password1"].label = "Пароль"
        self.fields["password2"].label = "Подтверждение пароля"

        # Русские подсказки
        self.fields["username"].help_text = (
            "Не более 150 символов. "
            "Разрешены буквы, цифры и символы @/./+/-/_."
        )

        self.fields["password1"].help_text = (
            "Пароль должен соответствовать следующим требованиям:\n"
            "• содержать не менее 8 символов;\n"
            "• не быть слишком простым или распространённым;\n"
            "• не состоять только из цифр;\n"
            "• не быть слишком похожим на ваш логин."
        )

        self.fields["password2"].help_text = (
            "Повторите пароль, чтобы подтвердить его."
        )

        # Добавляем Bootstrap-стили ко всем полям
        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "form-control form-control-lg",
                "placeholder": "Введите значение"
            })

        # Более подходящие подсказки для полей
        self.fields["username"].widget.attrs["placeholder"] = "Придумайте логин"
        self.fields["email"].widget.attrs["placeholder"] = "name@example.com"
        self.fields["password1"].widget.attrs["placeholder"] = "Придумайте пароль"
        self.fields["password2"].widget.attrs["placeholder"] = "Повторите пароль"

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]

        if commit:
            user.save()
        return user

class BookingForm(forms.Form):
    seat = forms.ModelChoiceField(
        queryset=Seat.objects.none(),
        label="Выберите место",
        empty_label="Выберите место",
        widget=forms.Select(attrs={"class": "form-select"}
    ))

    def __init__(self, *args, session=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.session = session

        if session is not None:
            # Получаем все места в зале выбранного сеанса.
            available_seats = Seat.objects.filter(
                hall=session.hall
            )

            # Исключаем места, на которые уже существует бронь.
            # Это соответствует текущему ограничению уникальности
            # session + seat в модели Booking.
            available_seats = available_seats.exclude(
                bookings__session=session
            ).distinct()
            self.fields["seat"].queryset = available_seats

    def clean_seat(self):
        #Доп проверка выбранного места
        seat = self.cleaned_data["seat"]

        if self.session is None:
            raise forms.ValidationError(
                "Не удалось определить сеанс."
            )

        if seat.hall_id != self.session.hall_id:
            raise forms.ValidationError(
                "Выбранное место не относится к залу этого сеанса."
            )

        if Booking.objects.filter(
            session=self.session,
            seat=seat
        ).exists():
            raise forms.ValidationError(
                "Это место уже забронировано."
            )

        return seat