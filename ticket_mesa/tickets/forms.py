from django import forms
from django.contrib.auth.hashers import make_password
from .models import Usuario

CARGO_CHOICES = [
    ('solicitante', 'Solicitante'),
    ('administrador', 'Administrador'),
    ('nivel2', 'Soporte Nivel 2'),
]


class LoginForm(forms.Form):
    correo = forms.EmailField(label='Correo')
    password = forms.CharField(widget=forms.PasswordInput, label='Contraseña')


class UsuarioCreationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label='Contraseña')
    cargo = forms.ChoiceField(choices=CARGO_CHOICES, label='Rol')

    class Meta:
        model = Usuario
        fields = ['nombre', 'correo', 'password', 'cargo']

    def save(self, commit=True):
        usuario = super().save(commit=False)
        usuario.password_hash = make_password(self.cleaned_data['password'])
        usuario.activo = True
        if commit:
            usuario.save()
        return usuario

from .models import Ticket

class TicketCreationForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['titulo', 'descripcion', 'categoria', 'prioridad']

class EscalarTicketForm(forms.Form):
    soporte = forms.ModelChoiceField(
        queryset=Usuario.objects.filter(cargo='nivel2'),
        label='Asignar a soporte N2'
    )

class ComentarioForm(forms.Form):
    comentario = forms.CharField(widget=forms.Textarea, label='Comentario')

from .models import Calificacion

class CalificacionForm(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ['calificacion', 'comentario']
        widgets = {
            'calificacion': forms.Select(choices=[(str(i), str(i)) for i in range(1, 6)]),
            'comentario': forms.Textarea(attrs={'rows': 3}),
        }