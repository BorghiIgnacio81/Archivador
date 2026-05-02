from django.contrib import admin
from django.contrib.admin.sites import AlreadyRegistered
from archivador.backup_cajas.models import Categoria, Material, Dueno, Casa, Habitacion, Caja, Objeto, Ubicacion

# Registrar modelos básicos con protección contra AlreadyRegistered
for model in (Categoria, Material, Dueno, Ubicacion, Casa, Habitacion, Caja, Objeto):
    try:
        admin.site.register(model)
    except AlreadyRegistered:
        pass
