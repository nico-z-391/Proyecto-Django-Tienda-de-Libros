from .models import Carrito

# un context processors es una funcion que injecta variables automaticamente en todas las plantillas del proyecto
# esto nos va a servir para que se pueda tener en este caso la bolita que posea el conteo de la cantidad de productos agragados al carrito del usuario
def carrito_total(request):
    total_items = 0
    if request.user.is_authenticated:
        carrito = Carrito.objects.filter(usuario=request.user).first()
        if carrito:
            total_items = carrito.total_items()
    return {'carrito_total_items': total_items}
