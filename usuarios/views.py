from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import RegistroForm, LoginForm
from django.contrib import messages

def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('Home')
    else:
        form = RegistroForm() # en caso que no se haga un post, se hara un get y se carga el formualario vacio para que lo complete
    return render(request, 'usuarios/registro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario) # django registra al usuario en la sesion permitiendo que acceda a las vistas
            return redirect('Home')
        else:
            # mostramos errores en consola
            print(form.errors)
            messages.error(request, 'Usuario o contraseñas incorrectos.')
    else:
        form = LoginForm()
    return render(request, 'usuarios/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

# decorador que permite tener la informacion del usuario segura
# vista protegida y no se puede acceder si es que no se autentica al usuario
# carga la vista de login en caso de que intente entrar por otros medios
@login_required
def perfil_view(request):
    return render(request, 'usuarios/perfil.html')
