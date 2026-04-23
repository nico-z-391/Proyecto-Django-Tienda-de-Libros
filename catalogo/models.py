from django.db import models

class Libro(models.Model):
    nombre = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=6, decimal_places=0)
    formato = models.CharField(max_length=50)
    imagen = models.CharField(max_length=200, default='libro.jpg')

    def __str__(self):
        return self.nombre
