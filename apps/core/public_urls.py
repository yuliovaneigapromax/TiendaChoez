from django.urls import path
from .views import tienda_inicio

urlpatterns = [path("", tienda_inicio, name="tienda_inicio")]
