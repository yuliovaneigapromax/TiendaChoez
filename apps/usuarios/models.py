from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    class Rol(models.TextChoices):
        ADMINISTRADOR = "ADMIN", "Administrador"
        VENDEDOR = "VENDEDOR", "Vendedor"
        BODEGA = "BODEGA", "Bodega"
        CLIENTE = "CLIENTE", "Cliente"

    rol = models.CharField(max_length=12, choices=Rol.choices, default=Rol.CLIENTE)
    telefono = models.CharField(max_length=20, blank=True)

    canton = models.CharField("cantón", max_length=40, blank=True)
    parroquia = models.CharField(max_length=60, blank=True)
    direccion = models.CharField("dirección", max_length=200, blank=True)
    foto = models.ImageField(upload_to="perfiles/", blank=True)

    @property
    def nombre_rol(self):
        return "Administrador" if self.is_superuser else self.get_rol_display()

    def __str__(self):
        return self.get_full_name() or self.username
