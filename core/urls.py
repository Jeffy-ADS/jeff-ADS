# core/urls.py
from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('portfolio.html', views.portfolio, name='portfolio'),
    path('contato.html', views.contato, name='contato'),
]