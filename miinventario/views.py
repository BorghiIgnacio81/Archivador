from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from .models import Ubicacion

def inicio(request):
    return render(request, 'miinventario/inicio.html')

class UbicacionListView(ListView):
    model = Ubicacion
    template_name = 'miinventario/ubicacion_list.html'
    context_object_name = 'ubicaciones'

class UbicacionCreateView(CreateView):
    model = Ubicacion
    fields = ['nombre', 'descripcion']
    template_name = 'miinventario/ubicacion_form.html'
    success_url = reverse_lazy('ubicacion_list')

class UbicacionDetailView(DetailView):
    model = Ubicacion
    template_name = 'miinventario/ubicacion_detail.html'
    context_object_name = 'ubicacion'

class UbicacionUpdateView(UpdateView):
    model = Ubicacion
    fields = ['nombre', 'descripcion']
    template_name = 'miinventario/ubicacion_form.html'
    success_url = reverse_lazy('ubicacion_list')

class UbicacionDeleteView(DeleteView):
    model = Ubicacion
    template_name = 'miinventario/ubicacion_confirm_delete.html'
    success_url = reverse_lazy('ubicacion_list')
