from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.db.models import F
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from apps.categorias.models import Categoria
from apps.productos.models import Producto
from apps.usuarios.models import Usuario


def es_personal(user):
    return user.is_superuser or user.rol in {"ADMIN", "VENDEDOR", "BODEGA"}


def tienda_inicio(request):
    productos = Producto.objects.filter(activo=True).select_related("categoria")
    categorias = Categoria.objects.filter(productos__activo=True).distinct()
    return render(request, "tienda/inicio.html", {"productos": productos, "categorias": categorias})


@login_required
def admin_dashboard(request):
    if not es_personal(request.user):
        raise PermissionDenied
    return render(request, "admin/dashboard.html", {
        "total_productos": Producto.objects.count(),
        "total_categorias": Categoria.objects.count(),
        "stock_bajo": Producto.objects.filter(activo=True, stock__lte=F("stock_minimo")).count(),
    })


class PersonalMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return es_personal(self.request.user)


class EditorMixin(PersonalMixin):
    """Solo administración y bodega pueden crear o editar."""
    template_name = "admin/formulario.html"

    def get_context_data(self, **kwargs):
        return super().get_context_data(nombre_modelo=self.model._meta.verbose_name, **kwargs)

    def test_func(self):
        u = self.request.user
        return u.is_superuser or u.rol in {"ADMIN", "BODEGA"}


class ProductoLista(PersonalMixin, ListView):
    queryset = Producto.objects.select_related("categoria")
    template_name = "admin/productos.html"
    paginate_by = 20


class CategoriaLista(PersonalMixin, ListView):
    model = Categoria
    template_name = "admin/categorias.html"


class ProductoMixin(EditorMixin):
    model = Producto
    fields = ["imagen", "nombre", "codigo", "categoria", "precio", "stock", "stock_minimo", "activo"]
    success_url = reverse_lazy("producto_lista")


class ProductoCrear(ProductoMixin, CreateView):
    pass


class ProductoEditar(ProductoMixin, UpdateView):
    pass


class CategoriaMixin(EditorMixin):
    model = Categoria
    fields = ["nombre", "descripcion"]
    success_url = reverse_lazy("categoria_lista")


class CategoriaCrear(CategoriaMixin, CreateView):
    pass


class CategoriaEditar(CategoriaMixin, UpdateView):
    pass


class AdminMixin(PersonalMixin):
    def test_func(self):
        u = self.request.user
        return u.is_superuser or u.rol == "ADMIN"


class UsuarioLista(AdminMixin, ListView):
    queryset = Usuario.objects.filter(is_superuser=False).order_by("username")
    template_name = "admin/usuarios.html"


class UsuarioRol(AdminMixin, UpdateView):
    queryset = Usuario.objects.filter(is_superuser=False)
    fields = ["rol"]
    template_name = "admin/formulario.html"
    success_url = reverse_lazy("usuario_lista")
    extra_context = {"nombre_modelo": "rol de usuario"}
