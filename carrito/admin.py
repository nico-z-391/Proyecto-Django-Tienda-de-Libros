from django.contrib import admin

from django.contrib import admin
from .models import Carrito, ItemCarrito

class ItemCarritoInline(admin.TabularInline):
    model = ItemCarrito
    extra = 0  # No mostrar filas vacías adicionales
    readonly_fields = ('subtotal',)  # Subtotal solo lectura

# Admin del carrito
@admin.register(Carrito)
class CarritoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'total_items',
    'total_precio', 'creado', 'actualizado')
    search_fields = ('usuario__username',)  # Buscar carritos por nombre de usuario
    inlines = [ItemCarritoInline]

# Admin de los items (opcional, también accesible por separado)
@admin.register(ItemCarrito)
class ItemCarritoAdmin(admin.ModelAdmin):
    list_display = ('carrito', 'libro', 'cantidad', 'subtotal')
    list_filter = ('carrito',)
    search_fields = ('libro__nombre',)
    readonly_fields = ('subtotal',)
