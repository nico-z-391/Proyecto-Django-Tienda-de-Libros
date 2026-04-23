from django.shortcuts import render

# visita a la pagina principal
def index(request):
    return render(request, 'Home/index.html')

# vista de la pagina de contacto
def contacto(request):
    return render(request, 'Home/contacto.html')