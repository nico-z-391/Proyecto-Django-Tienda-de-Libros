from django.db import models
from django.conf import settings
from catalogo.models import Libro

class Carrito(models.Model):
    """Carrito asociado a un usuario."""
    usuario = models.OneToOneField( # un usuario cuenta solo con un carrito
        settings.AUTH_USER_MODEL, # se utilizara el modelo de usuario activo en el proyecto
        on_delete=models.CASCADE, # si un usuario es eliminado de la db o borra su cuenta, se elimina en cascada el carrito que tenia
        related_name='carrito' # y con el nombre relacionado 'carrito' se permite acceder de manera simple al carrito de cada usuario
    )

    creado = models.DateTimeField(auto_now_add=True) # guarda la fecha y hora en que se creo el carrito del usuario
    actualizado = models.DateTimeField(auto_now=True) # guarda la fecha en la cual se haya modificado algo dentro del carrito

    # con esto podemos acceder al objeto usuario y ver su carrito de compras en la shell
    def __str__(self):
        return f"Carrito de {self.usuario.username}"

    # con esto podemos mostrar la suma de los productos que posea un objeto usuario en su carrito
    def total_items(self):
        """Cantidad total de libros en el carrito."""
        return sum(item.cantidad for item in self.items.all())

    # con esto se suma el total de productos del usuario en su carrito
    def total_precio(self):
        """Precio total del carrito."""
        return sum(item.subtotal() for item in self.items.all())


class ItemCarrito(models.Model):
    """Elemento individual del carrito (un libro y su cantidad)."""
    carrito = models.ForeignKey(Carrito, on_delete=models.CASCADE, related_name='items') # muchos items pertenecen a un mismo carrito pero solo uno a la vez
    libro = models.ForeignKey(Libro, on_delete=models.CASCADE) # muchos items pertenecen a un libro, pero solo pertenecen a un carrito
    cantidad = models.PositiveIntegerField(default=1) # cantidad de objetos y de un objeto en especifico que posea el usuario en su carrito

    # clase anidada, hace una restriccion en la db, esto para evitar duplicado (no puede existir el mismo elemento dos veces en el carrito)
    # puede existir un libro con cantidad de compra 2, pero no existira el libro y debajo el mismo
    class Meta:
        unique_together = ('carrito', 'libro')

    # esto nos muestra la cantidad de cada producto en el shell o en la pagina de admin
    def __str__(self):
        return f"{self.libro.nombre} x {self.cantidad}"

    # esto calcula el subtotal del item por la cantidad
    # asi calculamos el total de un solo producto para asi en la clase carrito sumarse con el resto de subtotales
    def subtotal(self):
        """Subtotal del item (precio * cantidad)."""
        return self.libro.precio * self.cantidad
