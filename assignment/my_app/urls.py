from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name='home'),
    path("zadanie1", views.zadanie1, name='zadanie1'),
    path("zadanie2", views.zadanie2, name='zadanie2'),
]