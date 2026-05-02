from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView

from .models import Categoria, Material, Dueno, Ubicacion, Objeto
from .forms import ObjetoForm

def inicio(request):
    return render(request, 'inventario/inicio.html')


# GENERIC CRUD PATTERN: List / Create / Detail / Update / Delete
class CategoriaListView(ListView):
    model = Categoria
    template_name = 'inventario/categoria_list.html'
    context_object_name = 'categorias'

class CategoriaCreateView(CreateView):
    model = Categoria
    fields = '__all__'
    template_name = 'inventario/categoria_form.html'
    success_url = reverse_lazy('categoria_list')

class CategoriaDetailView(DetailView):
    model = Categoria
    template_name = 'inventario/categoria_detail.html'
    context_object_name = 'categoria'

class CategoriaUpdateView(UpdateView):
    model = Categoria
    fields = '__all__'
    template_name = 'inventario/categoria_form.html'
    success_url = reverse_lazy('categoria_list')

class CategoriaDeleteView(DeleteView):
    model = Categoria
    template_name = 'inventario/categoria_confirm_delete.html'
    success_url = reverse_lazy('categoria_list')


class MaterialListView(ListView):
    model = Material
    template_name = 'inventario/material_list.html'
    context_object_name = 'materiales'

class MaterialCreateView(CreateView):
    model = Material
    fields = '__all__'
    template_name = 'inventario/material_form.html'
    success_url = reverse_lazy('material_list')

class MaterialDetailView(DetailView):
    model = Material
    template_name = 'inventario/material_detail.html'
    context_object_name = 'material'

class MaterialUpdateView(UpdateView):
    model = Material
    fields = '__all__'
    template_name = 'inventario/material_form.html'
    success_url = reverse_lazy('material_list')

class MaterialDeleteView(DeleteView):
    model = Material
    template_name = 'inventario/material_confirm_delete.html'
    success_url = reverse_lazy('material_list')


class UbicacionListView(ListView):
    model = Ubicacion
    template_name = 'inventario/ubi_list.html'
    context_object_name = 'ubicaciones'

class UbicacionCreateView(CreateView):
    model = Ubicacion
    fields = '__all__'
    template_name = 'inventario/ubi_form.html'
    success_url = reverse_lazy('ubicacion_list')

class UbicacionDetailView(DetailView):
    model = Ubicacion
    template_name = 'inventario/ubi_detail.html'
    context_object_name = 'ubicacion'

class UbicacionUpdateView(UpdateView):
    model = Ubicacion
    fields = '__all__'
    template_name = 'inventario/ubi_form.html'
    success_url = reverse_lazy('ubicacion_list')

class UbicacionDeleteView(DeleteView):
    model = Ubicacion
    template_name = 'inventario/ubi_confirm_delete.html'
    success_url = reverse_lazy('ubicacion_list')


class DuenoListView(ListView):
    model = Dueno
    template_name = 'inventario/dueno_list.html'
    context_object_name = 'duenos'

class DuenoCreateView(CreateView):
    model = Dueno
    fields = '__all__'
    template_name = 'inventario/dueno_form.html'
    success_url = reverse_lazy('dueno_list')

class DuenoDetailView(DetailView):
    model = Dueno
    template_name = 'inventario/dueno_detail.html'
    context_object_name = 'dueno'

class DuenoUpdateView(UpdateView):
    model = Dueno
    fields = '__all__'
    template_name = 'inventario/dueno_form.html'
    success_url = reverse_lazy('dueno_list')

class DuenoDeleteView(DeleteView):
    model = Dueno
    template_name = 'inventario/dueno_confirm_delete.html'
    success_url = reverse_lazy('dueno_list')


# Objetos CRUD Views
class ObjetoListView(ListView):
    model = Objeto
    template_name = 'inventario/objeto_list.html'
    context_object_name = 'objetos'

class ObjetoCreateView(CreateView):
    model = Objeto
    form_class = ObjetoForm
    template_name = 'inventario/objeto_form.html'
    success_url = reverse_lazy('objeto_list')

class ObjetoDetailView(DetailView):
    model = Objeto
    template_name = 'inventario/objeto_detail.html'
    context_object_name = 'objeto'

class ObjetoUpdateView(UpdateView):
    model = Objeto
    form_class = ObjetoForm
    template_name = 'inventario/objeto_form.html'
    success_url = reverse_lazy('objeto_list')

class ObjetoDeleteView(DeleteView):
    model = Objeto
    template_name = 'inventario/objeto_confirm_delete.html'
    success_url = reverse_lazy('objeto_list')