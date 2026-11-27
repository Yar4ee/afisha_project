from django.shortcuts import render
from .models import Movie

def index(request):
    #Все фильмы из бд
    movies = Movie.objects.all()
    #передача в шаблон страницы
    return render(request, 'index.html', {'movies': movies})
