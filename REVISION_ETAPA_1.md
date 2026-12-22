# Tienda Choez — revisión y limpieza, etapa 1

## Decisiones confirmadas
- Una única sucursal física.
- También habrá pedidos a través del sitio web.
- Las ventas presenciales y los pedidos web utilizarán un inventario centralizado.
- La tienda pública y el panel administrativo serán interfaces separadas.

## Cambios realizados en esta etapa
1. Se conserva `config/` como única configuración activa de Django.
2. Se eliminan del paquete las carpetas duplicadas/antiguas `core/` y `tiendachoez/` que no forman parte del `ROOT_URLCONF` activo.
3. Se excluyen `.venv/`, `.idea/`, `db.sqlite3`, bytecode y cachés. El entorno virtual anterior no debe trasladarse al servidor ni compartirse en Git.
4. Se refuerza `.gitignore` y se añade `.dockerignore`.
5. Se ordena la configuración por variables de entorno, con validaciones para impedir iniciar producción con la clave de ejemplo o sin hosts configurados.
6. Se añaden opciones de conexión PostgreSQL, CSRF trusted origins y ajustes base de cookies/HTTPS.
7. Se documenta la configuración local y las condiciones previas al despliegue.

## Hallazgos que quedan para las siguientes etapas
- La mayoría de `models.py`, `tests.py` y `admin.py` son esqueletos; todavía no hay catálogo, inventario ni flujo de compra/venta.
- Los indicadores del dashboard son valores de ejemplo y no consultan datos reales.
- Los enlaces del menú lateral todavía son marcadores y no deben considerarse módulos funcionales.
- El acceso al panel necesita una matriz de permisos por rol antes de publicar el sitio.
- No existe todavía registro de clientes, carrito, checkout, pago, entrega ni retiro en tienda.
- El inventario compartido necesita reglas transaccionales para evitar sobreventa cuando se vende en caja y se solicita por web al mismo tiempo.
- Falta una estrategia de almacenamiento persistente para imágenes y otros archivos multimedia en producción.
- Falta configurar y probar Gunicorn, Nginx/proxy, dominio, HTTPS, backups y monitoreo en DigitalOcean.

## Orden recomendado desde aquí
1. Confirmar que el proyecto limpio instala dependencias y supera `manage.py check` en el equipo local.
2. Diseñar permisos y perfiles de usuarios.
3. Crear categorías, productos y existencias.
4. Implementar movimientos de inventario y reglas atómicas.
5. Construir ventas de mostrador.
6. Construir catálogo web, carrito y pedidos, compartiendo el mismo stock.
7. Añadir pagos, despacho/retiro y reportes.
8. Ejecutar pruebas funcionales y de seguridad.
9. Preparar despliegue en DigitalOcean.

## Nota de compatibilidad
El proyecto declara Django 5.2 y Python 3.13. El entorno virtual incluido en el ZIP original fue excluido porque sus paquetes estaban compilados para Python 3.15; crear un entorno virtual nuevo con Python 3.13 es obligatorio.
