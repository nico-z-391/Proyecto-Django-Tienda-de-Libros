from django.shortcuts import render
from catalogo.models import Libro # lo utilizamos en el buscador
from django.core.paginator import Paginator # para realizar la paginacion en el buscador
from django.db.models import Q # para poder construir filtros de busqueda

def buscar_libros(request):
    # obtenemos el termino de busqueda
    query = request.GET.get('q', '')
    # filtrar por nombre del libro o autor/a que contenga la query
    resultados = Libro.objects.filter(
        Q(nombre__icontains=query) | Q(autor__icontains=query)
    ).order_by('id')

    # 6 libros por pagina
    paginator = Paginator(resultados, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # le pasamos la plantilla a un diccionario para luego iterarlo
    contexto = {
        'query': query,
        'Lista_libros': page_obj
    }

    return render(request, 'buscador/resultados_busqueda.html', contexto)






