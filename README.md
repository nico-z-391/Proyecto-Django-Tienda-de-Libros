# Proyecto Django: Tienda de Libros

Aplicación web de comercio electrónico de libros con autenticación de usuarios, catálogo con paginación, buscador y carrito de compras.

## Tecnologías

- Python 3
- Django
- SQLite
- Bootstrap

## Aplicaciones

- `catalogo` — listado y vista de detalle de libros con paginación
- `buscador` — búsqueda de libros por título o autor con paginación
- `carrito` — carrito de compras por usuario con cálculo de subtotales y total
- `usuarios` — registro, inicio de sesión y perfil de usuario
- `Home` — página principal

## Funcionalidades

- Registro e inicio de sesión de usuarios
- Catálogo de libros con paginación (6 libros por página)
- Búsqueda por título o autor
- Carrito de compras por usuario
- Agregar, eliminar y vaciar el carrito
- Cálculo automático de subtotales y total
- Contador de productos en el carrito visible en todas las páginas
- Rutas protegidas — solo accesibles con sesión activa
- Tema claro/oscuro con persistencia en el navegador

## Instalación local

```bash
git clone https://github.com/nico-z-391/Proyecto-Django-Tienda-de-Libros
cd nombre-repo
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Aprendizajes clave

- Arquitectura multiapp en Django
- Context processors para variables globales en plantillas
- Búsqueda con filtros Q y paginación
- Carrito de compras con relaciones OneToOne y ForeignKey
- Autenticación y protección de rutas con `@login_required`
- Tema claro/oscuro con localStorage y Bootstrap