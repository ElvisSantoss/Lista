from django.shortcuts import render, get_object_or_404, redirect

# Create your views here.
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from .models import Tarea
from .forms import TareaForm

def lista_tareas(request):
    filtro = request.GET.get('filtro', 'todas')
    
    if filtro == 'completadas':
        tareas = Tarea.objects.filter(completada=True)
    elif filtro == 'pendientes':
        tareas = Tarea.objects.filter(completada=False)
    else:
        tareas = Tarea.objects.all()
    
    return render(request, 'tareas/lista_tareas.html', {
        'tareas': tareas,
        'filtro_actual': filtro
    })

def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    
    return render(request, 'tareas/formulario_tarea.html', {'form': form})

def editar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    
    return render(request, 'tareas/formulario_tarea.html', {'form': form})

def toggle_completada(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = not tarea.completada
    tarea.save()
    return redirect('lista_tareas')

class EliminarTarea(DeleteView):
    model = Tarea
    template_name = 'tareas/confirmar_eliminar.html'
    success_url = reverse_lazy('lista_tareas')