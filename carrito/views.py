from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from catalogo.models import Libro
from .models import Carrito, ItemCarrito

@login_required
def agregar_al_carrito(request, libro_id):
    # el libro esbuscado por su id en la bd y se obtiene un error en caso que no exista
    libro = get_object_or_404(Libro, id= libro_id) 
    # se busca si el usuario tiene un carrito, si no existe se crea uno ( _ = ignora el mensaje si fue creado o no)
    # ya que get_or_create nos devuelve una tupla y  tiene dos valores: el objeto y un booleano(indica si existe)
    carrito, _ = Carrito.objects.get_or_create(usuario=request.user) 

    # buscamos si el libro esta en el carrito, si no existe simplemente lo reutiliza
    item, creado = ItemCarrito.objects.get_or_create(carrito=carrito, libro=libro)
    if not creado:
        item.cantidad += 1
    item.save()

    return redirect('catalogo:detalle_libro', pk=libro_id)

@login_required
def ver_carrito(request):
    # buscamos el carrito del usuario que hace la solicitud y si no existe crea uno nuevo
    carrito, _ = Carrito.objects.get_or_create(usuario=request.user)
    # se obtienen todos los objetivos que existan en el carrito incluso los de un mismo libro
    items = carrito.items.select_related('libro')
    # se calcula el total del carrito
    total = carrito.total_precio()
    return render(request, 'carrito/ver_carrito.html', {'carrito': carrito, 'items': items, 'total': total})

@login_required
def eliminar_del_carrito(request, libro_id):
    # buscamos el carrito del usuario que hace la solicitud y si no existe crea uno nuevo
    carrito, _ = Carrito.objects.get_or_create(usuario=request.user)
    item = carrito.items.filter(libro_id=libro_id).first()
    if item:
        item.delete()
    return redirect('carrito:ver_carrito')

@login_required
def limpiar_carrito(request):
    carrito, _ = Carrito.objects.get_or_create(usuario=request.user)
    carrito.items.all().delete()
    return redirect('carrito:ver_carrito')