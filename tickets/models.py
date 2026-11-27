from django.db import models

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
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='sessions')
    start_time = models.DateTimeField(verbose_name="Время начала")
    base_price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Базовая цена")
    hall_name = models.CharField(max_length=50, default="Зал 1", verbose_name="Название зала")

    def __str__(self):
        return f"{self.movie.title} - {self.start_time}"