from django.shortcuts import render, get_object_or_404
from .models import Movie

def index(request):
    #Все фильмы из бд
    movies = Movie.objects.all()
    #передача в шаблон страницы
    return render(request, 'index.html', {'movies': movies})

#ф-я для карточки фильма
def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, 'movie_detail.html', {'movie': movie})