from django import forms
from .models import Categoria, Objeto, Material, Dueno, Ubicacion

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']

class CategoriaSelectForm(forms.Form):
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(),
        empty_label="-- Selecciona una categoría --",
        widget=forms.Select(attrs={'class': 'select-categoria'})
    )

class ObjetoForm(forms.ModelForm):
    class Meta:
        model = Objeto
        fields = ['nombre', 'descripcion', 'categoria', 'materiales', 'dueno', 'ubicacion', 'estado', 'valor_estimado']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'materiales': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'dueno': forms.Select(attrs={'class': 'form-control'}),
            'ubicacion': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'valor_estimado': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['categoria'].queryset = Categoria.objects.all()
        self.fields['categoria'].empty_label = "-- Selecciona una categoría --"
        
        self.fields['materiales'].queryset = Material.objects.all()
        
        self.fields['dueno'].queryset = Dueno.objects.all()
        self.fields['dueno'].empty_label = "-- Selecciona un dueño --"
        
        self.fields['ubicacion'].queryset = Ubicacion.objects.all()
        self.fields['ubicacion'].empty_label = "-- Selecciona una ubicación --"