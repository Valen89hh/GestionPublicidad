from django import forms
from .models import Campaña, Anuncio

COMMON_INPUT_CLASS = 'block w-full text-gray-700 border border-gray-300 rounded-lg p-2 bg-white focus:outline-none focus:ring-2 focus:ring-blue-500'
FILE_INPUT_CLASS = 'block w-full text-gray-700 border border-gray-300 rounded-lg p-2 bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500'
TEXTAREA_CLASS = 'block w-full text-gray-700 border border-gray-300 rounded-lg p-3 bg-white focus:outline-none focus:ring-2 focus:ring-blue-500'
SELECT_CLASS = 'block w-full border border-gray-300 rounded-lg p-2 bg-white focus:outline-none focus:ring-2 focus:ring-blue-500'
DATE_INPUT_CLASS = COMMON_INPUT_CLASS

class CampañaForm(forms.ModelForm):
    class Meta:
        model = Campaña
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': COMMON_INPUT_CLASS}),
            'descripcion': forms.Textarea(attrs={'class': TEXTAREA_CLASS, 'rows': 4}),
            'fecha_inicio': forms.DateInput(attrs={'type': 'date', 'class': DATE_INPUT_CLASS}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date', 'class': DATE_INPUT_CLASS}),
            'imagen': forms.ClearableFileInput(attrs={'class': FILE_INPUT_CLASS}),
        }

class AnuncioForm(forms.ModelForm):
    class Meta:
        model = Anuncio
        fields = '__all__'
        widgets = {
            # Si tu campo FK se llama 'campaña' usa 'campaña' aquí
            'campaña': forms.Select(attrs={'class': SELECT_CLASS}),
            'titulo': forms.TextInput(attrs={'class': COMMON_INPUT_CLASS}),
            'contenido': forms.Textarea(attrs={'class': TEXTAREA_CLASS, 'rows': 4}),
            'fecha_publicacion': forms.DateInput(attrs={'type': 'date', 'class': DATE_INPUT_CLASS}),
            'imagen': forms.ClearableFileInput(attrs={'class': FILE_INPUT_CLASS}),
        }

