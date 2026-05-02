# Este archivo reexporta modelos desde la app `inventario` para evitar duplicación.
from django.db import models
from inventario.models import Categoria, Material, Dueno, Ubicacion, Objeto  # type: ignore

__all__ = [
    'Categoria', 'Material', 'Dueno', 'Ubicacion', 'Casa', 'Habitacion', 'Caja', 'Objeto'
]

class Casa(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Casa'
        verbose_name_plural = 'Casas'

    def __str__(self):
        return self.nombre


class Habitacion(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=100)
    casa = models.ForeignKey(Casa, on_delete=models.CASCADE, related_name='habitaciones')

    class Meta:
        verbose_name = 'Habitación'
        verbose_name_plural = 'Habitaciones'

    def __str__(self):
        return f"{self.nombre} - {self.casa.nombre}"


class Caja(models.Model):
    numero = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE, related_name='cajas')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Caja'
        verbose_name_plural = 'Cajas'
        ordering = ['numero']

    def __str__(self):
        return f"Caja {self.numero}: {self.nombre}"


__all__ = [
    'Categoria', 'Material', 'Dueno', 'Ubicacion', 'Objeto',
    'Casa', 'Habitacion', 'Caja'
]
