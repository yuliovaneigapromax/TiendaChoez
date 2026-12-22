# Tienda Choez

Sistema web para una tienda de variedades con **una sola sucursal física** y pedidos por Internet. Las ventas del mostrador y los pedidos en línea compartirán un inventario centralizado.

## Tecnologías base
- Python 3.13
- Django 5.2 LTS
- PostgreSQL
- AdminLTE 3.2.0-rc
- WhiteNoise y Gunicorn para preparar el despliegue

## Requisitos locales
- Python 3.13
- PostgreSQL instalado y ejecutándose
- Git (cuando se publique en GitHub)

## Preparación en Windows (PowerShell)
1. Abre esta carpeta en PyCharm.
2. Crea el entorno virtual: `py -3.13 -m venv .venv`
3. Actívalo: `.\.venv\Scripts\Activate.ps1`
4. Actualiza pip: `python -m pip install --upgrade pip`
5. Instala dependencias: `pip install -r requirements.txt`
6. Copia `.env.example` a `.env` y completa la contraseña de PostgreSQL.
7. Crea en PostgreSQL una base llamada `tienda_choez` y asigna los permisos al usuario configurado.
8. Ejecuta `python manage.py check`.
9. **Antes de la primera migración**, confirma que `AUTH_USER_MODEL = "usuarios.Usuario"` está configurado (ya está preparado).
10. Ejecuta `python manage.py makemigrations usuarios` y `python manage.py migrate`.
11. Crea el usuario administrador: `python manage.py createsuperuser`.
12. Inicia el servidor: `python manage.py runserver`.

## Direcciones locales
- Tienda pública: `http://127.0.0.1:8000/`
- Acceso del personal: `http://127.0.0.1:8000/cuenta/ingresar/`
- Panel: `http://127.0.0.1:8000/panel/`
- Administración Django: `http://127.0.0.1:8000/django-admin/`

## Aplicaciones
Las aplicaciones están separadas dentro de `apps/`: usuarios, categorías, productos, inventario, clientes, proveedores, compras, ventas, pedidos, pagos, reportes, configuración y core. La mayoría todavía son esqueletos; sus modelos, formularios, reglas de negocio, pruebas y permisos se implementarán por etapas.

## Decisión de inventario
Hay una sola sucursal. El inventario será compartido por ventas presenciales y pedidos web. En una etapa posterior definiremos cuándo se reserva/descuenta el stock, cómo se confirma el pedido y si se ofrece retiro en local o entrega.

## Seguridad y despliegue
- Nunca subas `.env`, claves, contraseñas ni bases de datos locales a GitHub.
- En producción configura `DEBUG=False`, `SECRET_KEY`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` y HTTPS.
- HSTS se mantiene desactivado inicialmente; solo se activa después de comprobar HTTPS.
- Configura PostgreSQL de producción y `DB_SSLMODE=require` si el proveedor lo exige.
- Ejecuta `python manage.py check --deploy` con las variables de producción antes del despliegue.
- Los archivos multimedia de clientes/productos requieren una estrategia de almacenamiento y copias de seguridad para producción.

## Estado actual
Esta es la base organizada de la aplicación: configuración Django/PostgreSQL, usuario personalizado, AdminLTE, página pública y panel inicial. **No es todavía un sistema de ventas terminado ni está listo para producción**. Consulta `REVISION_ETAPA_1.md` para el diagnóstico y las siguientes tareas.
