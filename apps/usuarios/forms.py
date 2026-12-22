from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .manabi import CANTONES, MANABI
from .models import Usuario


class IngresoForm(AuthenticationForm):
    def clean_username(self):
        dato = self.cleaned_data["username"].strip()
        if "@" in dato:
            usuario = Usuario.objects.filter(email__iexact=dato).first()
            if usuario:
                return usuario.username
        return dato


class UbicacionMixin(forms.Form):
    canton = forms.ChoiceField(label="Cantón", choices=CANTONES)
    parroquia = forms.CharField(label="Parroquia")
    direccion = forms.CharField(label="Dirección", max_length=200)

    def clean(self):
        datos = super().clean()
        if datos.get("parroquia") and datos["parroquia"] not in MANABI.get(datos.get("canton"), []):
            self.add_error("parroquia", "Elige una parroquia de ese cantón.")
        return datos


class RegistroForm(UbicacionMixin, UserCreationForm):
    first_name = forms.CharField(label="Nombre", max_length=150)
    last_name = forms.CharField(label="Apellido", max_length=150)
    email = forms.EmailField(label="Correo electrónico")
    telefono = forms.RegexField(
        label="Celular", regex=r"^\+?\d{9,15}$",
        error_messages={"invalid": "Escribe un celular válido, solo números."},
    )

    class Meta:
        model = Usuario
        fields = ["first_name", "last_name", "username", "email", "telefono", "canton", "parroquia", "direccion"]

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if Usuario.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Ya existe una cuenta con ese correo.")
        return email


class PerfilForm(UbicacionMixin, forms.ModelForm):
    first_name = forms.CharField(label="Nombre", max_length=150)
    last_name = forms.CharField(label="Apellido", max_length=150)
    email = forms.EmailField(label="Correo electrónico")
    telefono = forms.RegexField(label="Celular", regex=r"^\+?\d{9,15}$")

    class Meta:
        model = Usuario
        fields = ["foto", "first_name", "last_name", "email", "telefono", "canton", "parroquia", "direccion"]

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if Usuario.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Ese correo ya lo usa otra cuenta.")
        return email
