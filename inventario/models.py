from django.db import models

class Ubicacion(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Casa(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

class Habitacion(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=100)
    casa = models.ForeignKey(Casa, on_delete=models.CASCADE, related_name='habitaciones')

class Objeto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    cantidad = models.PositiveIntegerField(default=1)
    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE, related_name='objetos')
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    estado = models.CharField(max_length=50, choices=[('empaquetado', 'Empaquetado'), ('no empaquetado', 'No empaquetado')], default='no empaquetado')
