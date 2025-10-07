from django.db import models

# Create your models here.
class Campaña(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    imagen = models.ImageField(upload_to='campañas/')

    def __str__(self):
        return self.nombre


class Anuncio(models.Model):
    campaña = models.ForeignKey(Campaña, on_delete=models.CASCADE, related_name='anuncios')
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    fecha_publicacion = models.DateField()
    imagen = models.ImageField(upload_to='anuncios/')

    def __str__(self):
        return self.titulo