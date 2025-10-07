from django.urls import path
from . import views

urlpatterns = [
    path('campañas/', views.lista_campañas, name='lista_campañas'),
    path('campañas/nueva/', views.crear_campaña, name='crear_campaña'),
    path('campañas/editar/<int:id>/', views.editar_campaña, name='editar_campaña'),
    path('campañas/eliminar/<int:id>/', views.eliminar_campaña, name='eliminar_campaña'),

    path('anuncios/', views.lista_anuncios, name='lista_anuncios'),
    path('anuncios/nuevo/', views.crear_anuncio, name='crear_anuncio'),
    path('anuncios/editar/<int:id>/', views.editar_anuncio, name='editar_anuncio'),
    path('anuncios/eliminar/<int:id>/', views.eliminar_anuncio, name='eliminar_anuncio'),
]
