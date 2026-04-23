from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

# AbstractUser es el modelo que django trae por defecto para usuarios
class Usuario(AbstractUser):
    # sobreescribiendo el email que trae AbstractUser, para que sea unico cada usuario
    email = models.EmailField(unique=True)

    # Evitar conflictos de reverse accessors
    # con esto administramos grupos y permisos
    # cada usuario puede tener varios grupos y varios grupos a varios usuarios
    groups = models.ManyToManyField(
        Group,
        related_name='usuarios_set',
        blank=True,
        help_text='Grupos a los que pertenece este usuario.',
        verbose_name='groups',
    )

    # esto sirve para dar permisos individuales a un usuario en django
    # como agregar, gestionar, eliminar datos de un modelo
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='usuarios_user_set',
        blank=True,
        help_text='Permisos específicos para este usuario.',
        verbose_name='user permissions',
    )

    def __str__(self):
        return self.username