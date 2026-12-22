from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import IngresoForm, PerfilForm, RegistroForm
from .manabi import MANABI
from .models import Usuario


class IngresoView(LoginView):
    template_name = "admin/login.html"
    authentication_form = IngresoForm
    extra_context = {"manabi": MANABI}

    def get_success_url(self):
        # Los clientes no tienen acceso al panel, van a la tienda
        user = self.request.user
        if not user.is_superuser and user.rol == "CLIENTE":
            return reverse("tienda_inicio")
        return super().get_success_url()


@require_POST
def registro(request):
    form = RegistroForm(request.POST)
    if form.is_valid():
        login(request, form.save())  # siempre se crea con rol CLIENTE
        return redirect("tienda_inicio")
    return IngresoView.as_view(extra_context={"registro": form, "manabi": MANABI})(
        _como_get(request)
    )


def _como_get(request):
    request.method = "GET"
    return request


@login_required
def perfil(request):
    # Se edita una copia para que un formulario con errores no cambie request.user
    usuario = Usuario.objects.get(pk=request.user.pk)
    form = PerfilForm(request.POST or None, request.FILES or None, instance=usuario)
    if form.is_valid():
        form.save()
        messages.success(request, "Cambios guardados.")
        return redirect("perfil")
    return render(request, "admin/perfil.html", {"form": form, "manabi": MANABI})
