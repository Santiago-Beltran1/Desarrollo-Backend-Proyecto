from django.db import models

class Usuario(models.Model):
    usuario_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=120)
    correo = models.EmailField(unique=True, max_length=150)
    password_hash = models.CharField(max_length=255)
    telefono = models.CharField(max_length=30, blank=True, null=True)
    rol = models.CharField(
        max_length=20,
        choices=[('admin','admin'),('operador','operador'),('invitado','invitado')],
        default='operador'
    )
    ciudad = models.CharField(max_length=80, blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'usuario'

    def __str__(self):
        return f"{self.nombre} ({self.correo})"


class Invernadero(models.Model):
    invernadero_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=150)
    direccion = models.CharField(max_length=255, blank=True, null=True)
    ciudad = models.CharField(max_length=80, blank=True, null=True)
    usuario = models.ForeignKey(Usuario, on_delete=models.RESTRICT)
    area_m2 = models.DecimalField(max_digits=8, decimal_places=2, default=100.00)
    descripcion = models.TextField(blank=True, null=True)
    fecha_instalacion = models.DateField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'invernadero'

    def __str__(self):
        return self.nombre


class Sensor(models.Model):
    sensor_id = models.AutoField(primary_key=True)
    codigo_sensor = models.CharField(max_length=60, unique=True)
    tipo = models.CharField(
        max_length=30,
        choices=[
            ('temperatura','temperatura'),
            ('humedad','humedad'),
            ('co2','co2'),
            ('pm2_5','pm2_5'),
            ('pm10','pm10'),
            ('iluminacion','iluminacion'),
            ('multisensor','multisensor'),
        ]
    )
    modelo = models.CharField(max_length=100, blank=True, null=True)
    invernadero = models.ForeignKey(Invernadero, on_delete=models.CASCADE)
    latitud = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitud = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    fecha_instalacion = models.DateField(blank=True, null=True)
    estado = models.CharField(
        max_length=20,
        choices=[('activo','activo'),('inactivo','inactivo'),('mantenimiento','mantenimiento')],
        default='activo'
    )

    class Meta:
        db_table = 'sensor'

    def __str__(self):
        return f"{self.codigo_sensor} - {self.tipo}"


class Lectura(models.Model):
    lectura_id = models.BigAutoField(primary_key=True)
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE)
    tipo_medicion = models.CharField(max_length=60)
    valor = models.DecimalField(max_digits=10, decimal_places=3)
    unidad = models.CharField(max_length=20, blank=True, null=True)
    fecha_hora = models.DateTimeField()
    calidad_dato = models.CharField(
        max_length=20,
        choices=[('buena','buena'),('mala','mala'),('incompleta','incompleta')],
        default='buena'
    )
    procesada = models.BooleanField(default=False)

    class Meta:
        db_table = 'lectura'
        indexes = [
            models.Index(fields=['sensor', 'fecha_hora'], name='idx_lectura_sensor_fecha'),
        ]

    def __str__(self):
        return f"{self.sensor.codigo_sensor} - {self.tipo_medicion} @ {self.fecha_hora}"


class Alerta(models.Model):
    alerta_id = models.BigAutoField(primary_key=True)
    invernadero = models.ForeignKey(Invernadero, on_delete=models.CASCADE)
    sensor = models.ForeignKey(Sensor, on_delete=models.SET_NULL, null=True, blank=True)
    lectura = models.ForeignKey(Lectura, on_delete=models.SET_NULL, null=True, blank=True)
    nivel = models.CharField(
        max_length=20,
        choices=[('informativo','informativo'),('advertencia','advertencia'),('critica','critica')],
        default='informativo'
    )
    mensaje = models.TextField()
    fecha_hora = models.DateTimeField(auto_now_add=True)
    leida = models.BooleanField(default=False)
    usuario_destino = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True)
    resuelta = models.BooleanField(default=False)

    class Meta:
        db_table = 'alerta'
        indexes = [
            models.Index(fields=['invernadero'], name='idx_alerta_invernadero'),
        ]

    def __str__(self):
        return f"[{self.nivel}] {self.invernadero.nombre} - {self.mensaje[:40]}"
