from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # Categorías
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categorias/crear/', views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('categorias/<int:pk>/', views.CategoriaDetailView.as_view(), name='categoria_detail'),
    path('categorias/<int:pk>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('categorias/<int:pk>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),

    # Materiales
    path('materiales/', views.MaterialListView.as_view(), name='material_list'),
    path('materiales/crear/', views.MaterialCreateView.as_view(), name='material_create'),
    path('materiales/<int:pk>/', views.MaterialDetailView.as_view(), name='material_detail'),
    path('materiales/<int:pk>/editar/', views.MaterialUpdateView.as_view(), name='material_update'),
    path('materiales/<int:pk>/eliminar/', views.MaterialDeleteView.as_view(), name='material_delete'),

    # Ubicaciones
    path('ubicaciones/', views.UbicacionListView.as_view(), name='ubicacion_list'),
    path('ubicaciones/crear/', views.UbicacionCreateView.as_view(), name='ubicacion_create'),
    path('ubicaciones/<int:pk>/', views.UbicacionDetailView.as_view(), name='ubicacion_detail'),
    path('ubicaciones/<int:pk>/editar/', views.UbicacionUpdateView.as_view(), name='ubicacion_update'),
    path('ubicaciones/<int:pk>/eliminar/', views.UbicacionDeleteView.as_view(), name='ubicacion_delete'),

    # Dueños
    path('duenos/', views.DuenoListView.as_view(), name='dueno_list'),
    path('duenos/crear/', views.DuenoCreateView.as_view(), name='dueno_create'),
    path('duenos/<int:pk>/', views.DuenoDetailView.as_view(), name='dueno_detail'),
    path('duenos/<int:pk>/editar/', views.DuenoUpdateView.as_view(), name='dueno_update'),
    path('duenos/<int:pk>/eliminar/', views.DuenoDeleteView.as_view(), name='dueno_delete'),

    # Objetos
    path('objetos/', views.ObjetoListView.as_view(), name='objeto_list'),
    path('objetos/crear/', views.ObjetoCreateView.as_view(), name='objeto_create'),
    path('objetos/<int:pk>/', views.ObjetoDetailView.as_view(), name='objeto_detail'),
    path('objetos/<int:pk>/editar/', views.ObjetoUpdateView.as_view(), name='objeto_update'),
    path('objetos/<int:pk>/eliminar/', views.ObjetoDeleteView.as_view(), name='objeto_delete'),
]