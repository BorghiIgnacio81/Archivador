from django.contrib import admin
from django.contrib.admin.sites import AlreadyRegistered
from .models import Categoria, Material, Dueno

for model in (Categoria, Material, Dueno):
    try:
        admin.site.register(model)
    except AlreadyRegistered:
        pass
# ...existing code...
from django.contrib import admin
from django.contrib.admin.sites import AlreadyRegistered
from .models import Categoria, Material, Dueno, Ubicacion

for model in (Categoria, Material, Dueno, Ubicacion):
    try:
        admin.site.register(model)
    except AlreadyRegistered:
        pass
# ...existing code...