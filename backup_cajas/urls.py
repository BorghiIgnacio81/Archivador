from django.urls import path
from . import views

app_name = 'backup_cajas'

urlpatterns = [
    path('cajas/', views.lista_cajas, name='lista_cajas'),
    path('cajas/crear/', views.crear_caja, name='crear_caja'),
    path('cajas/<int:pk>/', views.detalle_caja, name='detalle_caja'),
    path('cajas/<int:pk>/editar/', views.editar_caja, name='editar_caja'),
    path('cajas/<int:pk>/eliminar/', views.eliminar_caja, name='eliminar_caja'),
]
