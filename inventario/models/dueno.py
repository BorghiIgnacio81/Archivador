from django.db import models

class Dueno(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    identificacion = models.CharField(max_length=50, blank=True, null=True)  # campo añadido

    def __str__(self):
        return self.nombre