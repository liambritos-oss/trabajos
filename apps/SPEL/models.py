from django.db import models

categoria_CHOICES = [
        ('infrastructura', 'Infrastructura'),
        ('comedor', 'Comedor'),
        ('insumos', 'Insumo'),
    ]

class Publicacion(models.Model):
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(choices=categoria_CHOICES)
    institucion = models.CharField(max_length=100)
    categoria = models.CharField(max_length=100)
    gravedad = models.CharField(max_length=50)
    
    def __str__(self):
            return self.titulo
