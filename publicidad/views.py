from django.shortcuts import render, redirect, get_object_or_404
from .models import Campaña, Anuncio
from .forms import CampañaForm, AnuncioForm

# --- Campaña ---
def lista_campañas(request):
    campañas = Campaña.objects.all()
    return render(request, 'publicidad/campañas_lista.html', {'campañas': campañas})

def crear_campaña(request):
    if request.method == 'POST':
        form = CampañaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_campañas')
    else:
        form = CampañaForm()
    return render(request, 'publicidad/campaña_form.html', {'form': form})

def editar_campaña(request, id):
    campaña = get_object_or_404(Campaña, id=id)
    form = CampañaForm(request.POST or None, request.FILES or None, instance=campaña)
    if form.is_valid():
        form.save()
        return redirect('lista_campañas')
    return render(request, 'publicidad/campaña_form.html', {'form': form})

def eliminar_campaña(request, id):
    campaña = get_object_or_404(Campaña, id=id)
    campaña.delete()
    return redirect('lista_campañas')

# --- Anuncio ---
def lista_anuncios(request):
    anuncios = Anuncio.objects.all()
    return render(request, 'publicidad/anuncios_lista.html', {'anuncios': anuncios})

def crear_anuncio(request):
    if request.method == 'POST':
        form = AnuncioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_anuncios')
    else:
        form = AnuncioForm()
    return render(request, 'publicidad/anuncio_form.html', {'form': form})

def editar_anuncio(request, id):
    anuncio = get_object_or_404(Anuncio, id=id)
    form = AnuncioForm(request.POST or None, request.FILES or None, instance=anuncio)
    if form.is_valid():
        form.save()
        return redirect('lista_anuncios')
    return render(request, 'publicidad/anuncio_form.html', {'form': form})

def eliminar_anuncio(request, id):
    anuncio = get_object_or_404(Anuncio, id=id)
    anuncio.delete()
    return redirect('lista_anuncios')
