from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tareas, name='lista_tareas'),
    path('crear/', views.crear_tarea, name='crear_tarea'),
    path('editar/<int:pk>/', views.editar_tarea, name='editar_tarea'),
    path('toggle/<int:pk>/', views.toggle_completada, name='toggle_completada'),
    path('eliminar/<int:pk>/', views.EliminarTarea.as_view(), name='eliminar_tarea'),
]