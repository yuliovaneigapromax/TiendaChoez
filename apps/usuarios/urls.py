from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

clave = "admin/clave.html"

urlpatterns = [
    path("ingresar/", views.IngresoView.as_view(), name="admin_login"),
    path("clave/", auth_views.PasswordResetView.as_view(template_name=clave), name="password_reset"),
    path("clave/enviada/", auth_views.PasswordResetDoneView.as_view(template_name=clave, extra_context={"mensaje": "Si el correo está registrado, recibirás un enlace para cambiar tu contraseña."}), name="password_reset_done"),
    path("clave/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(template_name=clave), name="password_reset_confirm"),
    path("clave/lista/", auth_views.PasswordResetCompleteView.as_view(template_name=clave, extra_context={"mensaje": "Tu contraseña se cambió. Ya puedes iniciar sesión."}), name="password_reset_complete"),
    path("perfil/", views.perfil, name="perfil"),
    path("perfil/clave/", auth_views.PasswordChangeView.as_view(template_name=clave, success_url="/cuenta/perfil/"), name="password_change"),
    path("registro/", views.registro, name="registro"),
    path("salir/", auth_views.LogoutView.as_view(), name="admin_logout"),
]
