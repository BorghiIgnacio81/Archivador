from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('ubicaciones/', views.UbicacionListView.as_view(), name='ubicacion_list'),
    path('ubicaciones/crear/', views.UbicacionCreateView.as_view(), name='ubicacion_create'),
    path('ubicaciones/<int:pk>/', views.UbicacionDetailView.as_view(), name='ubicacion_detail'),
    path('ubicaciones/<int:pk>/editar/', views.UbicacionUpdateView.as_view(), name='ubicacion_update'),
    path('ubicaciones/<int:pk>/eliminar/', views.UbicacionDeleteView.as_view(), name='ubicacion_delete'),
]
