from django.urls import path
from . import views

urlpatterns = [
    path('', views.buscar_libros, name='buscar_libros')
]