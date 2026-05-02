from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from archivador.backup_cajas.models import Casa, Habitacion, Categoria, Caja, Objeto, Material, Dueno, Ubicacion
from archivador.backup_cajas.forms import CajaForm, MaterialForm, CategoriaForm, DuenoForm

# Vista principal (puede coincidir con inventario/inicio)
def index(request):
    return render(request, 'inventario/inicio.html')

# CRUD para Cajas (implementación mínima que ya existe en attachments)

def lista_cajas(request):
    cajas = Caja.objects.select_related('habitacion__casa').all()
    return render(request, 'backup_cajas/lista_cajas.html', {'cajas': cajas})


def detalle_caja(request, pk):
    caja = get_object_or_404(Caja, pk=pk)
    objetos = caja.objetos.all()
    return render(request, 'backup_cajas/detalle_caja.html', {'caja': caja, 'objetos': objetos})


def crear_caja(request):
    if request.method == 'POST':
        form = CajaForm(request.POST)
        if form.is_valid():
            caja = form.save()
            messages.success(request, 'Caja creada correctamente')
            return redirect('backup_cajas:lista_cajas')
    else:
        form = CajaForm()
    return render(request, 'backup_cajas/crear_caja.html', {'form': form})


def editar_caja(request, pk):
    caja = get_object_or_404(Caja, pk=pk)
    if request.method == 'POST':
        form = CajaForm(request.POST, instance=caja)
        if form.is_valid():
            form.save()
            messages.success(request, 'Caja actualizada')
            return redirect('backup_cajas:detalle_caja', pk=caja.pk)
    else:
        form = CajaForm(instance=caja)
    return render(request, 'backup_cajas/editar_caja.html', {'form': form, 'caja': caja})


def eliminar_caja(request, pk):
    caja = get_object_or_404(Caja, pk=pk)
    if request.method == 'POST':
        caja.delete()
        messages.success(request, 'Caja eliminada')
        return redirect('backup_cajas:lista_cajas')
    return render(request, 'backup_cajas/eliminar_caja.html', {'caja': caja})
