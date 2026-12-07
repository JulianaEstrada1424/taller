from django.contrib import admin
from .models import Tecnico, Vehiculo, OrdenServicio

@admin.register(Tecnico)
class TecnicoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cedula', 'apellido', 'nombre', 'certificacion', 'telefono')
    search_fields = ('cedula', 'apellido', 'nombre')

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('id', 'placa', 'marca', 'modelo', 'capacidad_bateria_kwh')
    search_fields = ('placa', 'marca', 'modelo')

@admin.register(OrdenServicio)
class OrdenServicioAdmin(admin.ModelAdmin):
    list_display = ('numero_orden', 'vehiculo', 'tecnico', 'costo_reparacion', 'estado', 'fecha_ingreso')
    list_filter = ('estado', 'fecha_ingreso')
    search_fields = ('numero_orden', 'vehiculo__placa', 'tecnico__apellido')