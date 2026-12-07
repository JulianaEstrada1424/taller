from django.db import models

class Tecnico(models.Model):
    id = models.AutoField(primary_key=True)
    cedula = models.CharField(max_length=10, unique=True)
    apellido = models.CharField(max_length=150)
    nombre = models.CharField(max_length=150)
    certificacion = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.cedula}: {self.apellido} {self.nombre}"

class Vehiculo(models.Model):
    id = models.AutoField(primary_key=True)
    placa = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    capacidad_bateria_kwh = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.placa} - {self.marca} {self.modelo}"

class OrdenServicio(models.Model):
    id = models.AutoField(primary_key=True)
    numero_orden = models.CharField(max_length=20, unique=True)
    fecha_ingreso = models.DateTimeField(auto_now_add=True)
    tecnico = models.ForeignKey(Tecnico, on_delete=models.PROTECT)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.PROTECT)
    diagnostico = models.TextField()
    costo_reparacion = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    estado = models.CharField(max_length=20, default='PENDIENTE')

    def __str__(self):
        return f"Orden #{self.numero_orden} ({self.vehiculo.placa})"