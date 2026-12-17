from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import ProtectedError, F
from decimal import Decimal
from django.http import JsonResponse
from .models import Tecnico, Vehiculo, OrdenServicio, Factura

# ==================== INICIO ====================
def inicio(request):
    return redirect('/tecnicos/')

# ==================== TÉCNICOS ====================
def listar_tecnicos(request):
    tecnicos = Tecnico.objects.all()
    return render(request, 'tecnicos/tecnicos.html', {'tecnicos': tecnicos})

def nuevo_tecnico(request):
    return render(request, 'tecnicos/nuevoTecnico.html')

def guardar_tecnico(request):
    if request.method == 'POST':
        cedula = request.POST['cedula']
        apellido = request.POST['apellido']
        nombre = request.POST['nombre']
        certificacion = request.POST['certificacion']
        telefono = request.POST['telefono']
        Tecnico.objects.create(
            cedula=cedula,
            apellido=apellido,
            nombre=nombre,
            certificacion=certificacion,
            telefono=telefono
        )
        messages.success(request, 'Técnico registrado exitosamente.')
    return redirect('/tecnicos/')

def editar_tecnico(request, id):
    tecnico = get_object_or_404(Tecnico, id=id)
    return render(request, 'tecnicos/editarTecnico.html', {'tecnico': tecnico})

def actualizar_tecnico(request):
    if request.method == 'POST':
        tecnico = get_object_or_404(Tecnico, id=request.POST['id'])
        tecnico.cedula = request.POST['cedula']
        tecnico.apellido = request.POST['apellido']
        tecnico.nombre = request.POST['nombre']
        tecnico.certificacion = request.POST['certificacion']
        tecnico.telefono = request.POST['telefono']
        tecnico.save()
        messages.success(request, 'Técnico actualizado correctamente.')
    return redirect('/tecnicos/')

def eliminar_tecnico(request, id):
    tecnico = get_object_or_404(Tecnico, id=id)
    try:
        tecnico.delete()
        messages.success(request, 'Técnico eliminado exitosamente.')
    except ProtectedError:
        messages.error(request, 'No se puede eliminar: este técnico tiene órdenes de servicio asignadas.')
    return redirect('/tecnicos/')

def api_tecnicos(request):
    tecnicos = list(Tecnico.objects.values('id', 'cedula', 'apellido', 'nombre', 'certificacion', 'telefono'))
    return JsonResponse({'data': tecnicos})

# ==================== VEHÍCULOS ====================
def listar_vehiculos(request):
    vehiculos = Vehiculo.objects.all()
    return render(request, 'vehiculos/vehiculos.html', {'vehiculos': vehiculos})

def nuevo_vehiculo(request):
    return render(request, 'vehiculos/nuevoVehiculo.html')

def guardar_vehiculo(request):
    if request.method == 'POST':
        placa = request.POST['placa']
        marca = request.POST['marca']
        modelo = request.POST['modelo']
        capacidad_bateria_kwh = request.POST['capacidad_bateria_kwh']
        Vehiculo.objects.create(
            placa=placa,
            marca=marca,
            modelo=modelo,
            capacidad_bateria_kwh=capacidad_bateria_kwh
        )
        messages.success(request, 'Vehículo registrado exitosamente.')
    return redirect('/vehiculos/')

def editar_vehiculo(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)
    return render(request, 'vehiculos/editarVehiculo.html', {'vehiculo': vehiculo})

def actualizar_vehiculo(request):
    if request.method == 'POST':
        vehiculo = get_object_or_404(Vehiculo, id=request.POST['id'])
        vehiculo.placa = request.POST['placa']
        vehiculo.marca = request.POST['marca']
        vehiculo.modelo = request.POST['modelo']
        vehiculo.capacidad_bateria_kwh = request.POST['capacidad_bateria_kwh']
        vehiculo.save()
        messages.success(request, 'Vehículo actualizado correctamente.')
    return redirect('/vehiculos/')

def eliminar_vehiculo(request, id):
    vehiculo = get_object_or_404(Vehiculo, id=id)
    try:
        vehiculo.delete()
        messages.success(request, 'Vehículo eliminado exitosamente.')
    except ProtectedError:
        messages.error(request, 'No se puede eliminar: este vehículo tiene órdenes de servicio registradas.')
    return redirect('/vehiculos/')

def api_vehiculos(request):
    vehiculos = list(Vehiculo.objects.values('id', 'placa', 'marca', 'modelo', 'capacidad_bateria_kwh'))
    return JsonResponse({'data': vehiculos})

# ==================== ÓRDENES DE SERVICIO ====================
def listar_ordenes(request):
    ordenes = OrdenServicio.objects.select_related('tecnico', 'vehiculo').all()
    return render(request, 'ordenes/ordenes.html', {'ordenes': ordenes})

def nueva_orden(request):
    tecnicos = Tecnico.objects.all()
    vehiculos = Vehiculo.objects.all()
    return render(request, 'ordenes/nuevaOrden.html', {'tecnicos': tecnicos, 'vehiculos': vehiculos})

def guardar_orden(request):
    if request.method == 'POST':
        OrdenServicio.objects.create(
            numero_orden=request.POST['numero_orden'],
            tecnico_id=request.POST['tecnico'],
            vehiculo_id=request.POST['vehiculo'],
            diagnostico=request.POST['diagnostico'],
            costo_reparacion=request.POST['costo_reparacion'],
            estado=request.POST['estado']
        )
        messages.success(request, 'Orden de servicio registrada exitosamente.')
    return redirect('/ordenes/')

def editar_orden(request, id):
    orden = get_object_or_404(OrdenServicio, id=id)
    tecnicos = Tecnico.objects.all()
    vehiculos = Vehiculo.objects.all()
    return render(request, 'ordenes/editarOrden.html', {
        'orden': orden,
        'tecnicos': tecnicos,
        'vehiculos': vehiculos
    })

def actualizar_orden(request):
    if request.method == 'POST':
        orden = get_object_or_404(OrdenServicio, id=request.POST['id'])
        orden.numero_orden = request.POST['numero_orden']
        orden.tecnico_id = request.POST['tecnico']
        orden.vehiculo_id = request.POST['vehiculo']
        orden.diagnostico = request.POST['diagnostico']
        orden.costo_reparacion = request.POST['costo_reparacion']
        orden.estado = request.POST['estado']
        orden.save()
        messages.success(request, 'Orden de servicio actualizada correctamente.')
    return redirect('/ordenes/')

def eliminar_orden(request, id):
    orden = get_object_or_404(OrdenServicio, id=id)
    orden.delete()
    messages.success(request, 'Orden de servicio eliminada exitosamente.')
    return redirect('/ordenes/')

def api_ordenes(request):
    ordenes = list(OrdenServicio.objects.annotate(
        vehiculo_placa=F('vehiculo__placa'),
        vehiculo_marca=F('vehiculo__marca'),
        tecnico_apellido=F('tecnico__apellido'),
        tecnico_nombre=F('tecnico__nombre')
    ).values(
        'id', 'numero_orden', 'fecha_ingreso', 'vehiculo_placa',
        'vehiculo_marca', 'tecnico_apellido', 'tecnico_nombre',
        'diagnostico', 'costo_reparacion', 'estado'
    ))
    return JsonResponse({'data': ordenes})

# ==================== FACTURACIÓN ====================
def listar_facturas(request):
    facturas = Factura.objects.select_related('orden', 'orden__vehiculo').all().order_by('-fecha_emision')
    return render(request, 'facturas/facturas.html', {'facturas': facturas})

def nueva_factura(request):
    ordenes_disponibles = OrdenServicio.objects.filter(estado='FINALIZADO', factura__isnull=True)
    return render(request, 'facturas/nuevaFactura.html', {'ordenes': ordenes_disponibles})

def guardar_factura(request):
    if request.method == 'POST':
        orden = get_object_or_404(OrdenServicio, id=request.POST['orden'])
        subtotal = orden.costo_reparacion
        iva = (subtotal * Decimal('0.15')).quantize(Decimal('0.01'))
        total = subtotal + iva

        Factura.objects.create(
            numero_factura=request.POST['numero_factura'],
            orden=orden,
            cliente_nombre=request.POST['cliente_nombre'],
            cliente_identificacion=request.POST['cliente_identificacion'],
            subtotal=subtotal,
            iva=iva,
            total=total,
            metodo_pago=request.POST['metodo_pago']
        )
        messages.success(request, 'Factura generada exitosamente.')
    return redirect('/facturas/')

def ver_factura(request, id):
    factura = get_object_or_404(Factura.objects.select_related('orden', 'orden__vehiculo', 'orden__tecnico'), id=id)
    return render(request, 'facturas/verFactura.html', {'factura': factura})

def eliminar_factura(request, id):
    factura = get_object_or_404(Factura, id=id)
    factura.delete()
    messages.success(request, 'Factura anulada/eliminada correctamente.')
    return redirect('/facturas/')

def api_facturas(request):
    facturas = list(Factura.objects.annotate(
        orden_numero=F('orden__numero_orden'),
        vehiculo_placa=F('orden__vehiculo__placa')
    ).values(
        'id', 'numero_factura', 'fecha_emision', 'orden_numero',
        'vehiculo_placa', 'cliente_nombre', 'cliente_identificacion',
        'subtotal', 'iva', 'total', 'metodo_pago'
    ))
    return JsonResponse({'data': facturas})