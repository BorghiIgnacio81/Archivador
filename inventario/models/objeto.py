from django.db import models

class Objeto(models.Model):
    ESTADO_CHOICES = [
        ('nuevo', 'Nuevo'),
        ('bueno', 'Bueno'),
        ('usado', 'Usado'),
        ('danado', 'Dañado'),
    ]

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    categoria = models.ForeignKey('inventario.Categoria', on_delete=models.PROTECT, related_name='objetos')
    materiales = models.ManyToManyField('inventario.Material', blank=True, related_name='objetos')
    dueno = models.ForeignKey('inventario.Dueno', on_delete=models.SET_NULL, null=True, blank=True, related_name='objetos')
    ubicacion = models.ForeignKey('inventario.Ubicacion', on_delete=models.SET_NULL, null=True, blank=True, related_name='objetos')
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='bueno')
    valor_estimado = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.nombre