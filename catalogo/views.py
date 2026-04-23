from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from catalogo.models import Libro

def lista_libros(request):
    # obteniendo el queryset que aparece de la bd manteniendo un orden de productos
    libros = Libro.objects.all().order_by('id')
    # mostramos 6 libros por pagina
    paginator = Paginator(libros, 6)
    # obtenemos el numero de paginas desde la url (buscamos parametro page en la url)
    page_number = request.GET.get('page')
    # obtenemos los objetos de esa pagina
    page_obj = paginator.get_page(page_number)
    # le pasamos la plantilla a un diccionario para luego iterarlo
    contexto_catalogo_libros = {'lista_libros': page_obj}
    return render(request, 'catalogo/lista_libros.html', contexto_catalogo_libros)

def detalle_libro(request, pk):
    # obtenemos el libro pero mostraremos un error 404 si no existe
    libro = get_object_or_404(Libro, pk=pk) # modelo y la primary key(id)
    # creamos el contexto que pasaremos a la plantilla
    contexto = {'libro': libro}
    # renderizamos la plantilla de detalle
    return render(request, 'catalogo/detalle_libro.html', contexto)