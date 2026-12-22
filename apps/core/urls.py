from django.urls import path

from . import views

urlpatterns = [
    path("", views.admin_dashboard, name="admin_dashboard"),
    path("productos/", views.ProductoLista.as_view(), name="producto_lista"),
    path("productos/nuevo/", views.ProductoCrear.as_view(), name="producto_crear"),
    path("productos/<int:pk>/", views.ProductoEditar.as_view(), name="producto_editar"),
    path("categorias/", views.CategoriaLista.as_view(), name="categoria_lista"),
    path("categorias/nueva/", views.CategoriaCrear.as_view(), name="categoria_crear"),
    path("categorias/<int:pk>/", views.CategoriaEditar.as_view(), name="categoria_editar"),
    path("usuarios/", views.UsuarioLista.as_view(), name="usuario_lista"),
    path("usuarios/<int:pk>/", views.UsuarioRol.as_view(), name="usuario_rol"),
]
