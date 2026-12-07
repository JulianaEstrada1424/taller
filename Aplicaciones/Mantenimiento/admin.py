from django.contrib import admin
from .models import Tecnico, Vehiculo, OrdenServicio

admin.site.register(Tecnico)
admin.site.register(Vehiculo)
admin.site.register(OrdenServicio)