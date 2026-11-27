from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from tickets import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='home'), #рендер через функцию в views
    path('movie/1/', TemplateView.as_view(template_name='movie_detail.html'), name='movie'),
    path('seats/', TemplateView.as_view(template_name='seat_selection.html'), name='seats'),
    path('checkout/', TemplateView.as_view(template_name='checkout.html'), name='checkout'),
    path('profile/', TemplateView.as_view(template_name='profile.html'), name='profile'),
    path('login/', TemplateView.as_view(template_name='login.html'), name='login'),
]
