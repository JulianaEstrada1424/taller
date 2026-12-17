from django.urls import path
from . import views

urlpatterns = [
    # Inicio y CRUD Técnicos
    path('', views.inicio, name='inicio'),
    path('tecnicos/', views.listar_tecnicos, name='listar_tecnicos'),
    path('nuevoTecnico/', views.nuevo_tecnico, name='nuevo_tecnico'),
    path('guardarTecnico/', views.guardar_tecnico, name='guardar_tecnico'),
    path('editarTecnico/<int:id>/', views.editar_tecnico, name='editar_tecnico'),
    path('actualizarTecnico/', views.actualizar_tecnico, name='actualizar_tecnico'),
    path('eliminarTecnico/<int:id>/', views.eliminar_tecnico, name='eliminar_tecnico'),

    # CRUD Vehículos
    path('vehiculos/', views.listar_vehiculos, name='listar_vehiculos'),
    path('nuevoVehiculo/', views.nuevo_vehiculo, name='nuevo_vehiculo'),
    path('guardarVehiculo/', views.guardar_vehiculo, name='guardar_vehiculo'),
    path('editarVehiculo/<int:id>/', views.editar_vehiculo, name='editar_vehiculo'),
    path('actualizarVehiculo/', views.actualizar_vehiculo, name='actualizar_vehiculo'),
    path('eliminarVehiculo/<int:id>/', views.eliminar_vehiculo, name='eliminar_vehiculo'),

    # CRUD Órdenes de Servicio
    path('ordenes/', views.listar_ordenes, name='listar_ordenes'),
    path('nuevaOrden/', views.nueva_orden, name='nueva_orden'),
    path('guardarOrden/', views.guardar_orden, name='guardar_orden'),
    path('editarOrden/<int:id>/', views.editar_orden, name='editar_orden'),
    path('actualizarOrden/', views.actualizar_orden, name='actualizar_orden'),
    path('eliminarOrden/<int:id>/', views.eliminar_orden, name='eliminar_orden'),

    # Módulo de Facturación
    path('facturas/', views.listar_facturas, name='listar_facturas'),
    path('nuevaFactura/', views.nueva_factura, name='nueva_factura'),
    path('guardarFactura/', views.guardar_factura, name='guardar_factura'),
    path('verFactura/<int:id>/', views.ver_factura, name='ver_factura'),
    path('eliminarFactura/<int:id>/', views.eliminar_factura, name='eliminar_factura'),
    path('api/tecnicos/', views.api_tecnicos, name='api_tecnicos'),
    path('api/vehiculos/', views.api_vehiculos, name='api_vehiculos'),
    path('api/ordenes/', views.api_ordenes, name='api_ordenes'),
    path('api/facturas/', views.api_facturas, name='api_facturas'),
]