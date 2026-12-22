from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations

USUARIOS = [
    ("admin1", "Admin123*Choez", "ADMIN", "Ana", "Zambrano"),
    ("empleado1", "Empleado123*Choez", "VENDEDOR", "Luis", "Moreira"),
    ("cliente1", "Cliente123*Choez", "CLIENTE", "Maria", "Cedeno"),
]


def crear(apps, schema_editor):
    # Solo en desarrollo: estas claves son conocidas y no deben llegar a producción
    if not settings.DEBUG:
        return
    Usuario = apps.get_model("usuarios", "Usuario")
    for user, clave, rol, nombre, apellido in USUARIOS:
        Usuario.objects.get_or_create(username=user, defaults={
            "password": make_password(clave), "rol": rol, "first_name": nombre,
            "last_name": apellido, "email": user + "@tiendachoez.local",
        })


class Migration(migrations.Migration):
    dependencies = [("usuarios", "0002_usuario_canton_usuario_direccion_usuario_foto_and_more")]
    operations = [migrations.RunPython(crear, migrations.RunPython.noop)]
