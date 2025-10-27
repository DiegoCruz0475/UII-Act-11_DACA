from django import forms
from .models import Producto, Proveedor

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'tipo', 'material', 'precio', 'stock', 'foto', 'proveedor']
        widgets = {
            'precio': forms.NumberInput(attrs={'step': '0.01'}),
        }

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ['nombre', 'direccion', 'telefono', 'correo', 'tipo_suministro']
        widgets = {
            'correo': forms.EmailInput(),
        }