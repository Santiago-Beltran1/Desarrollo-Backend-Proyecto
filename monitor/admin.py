from django.contrib import admin
from .models import Usuario, Invernadero, Sensor, Lectura, Alerta

# Register your models here.

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario_id','nombre','correo','rol','ciudad','activo')

@admin.register(Invernadero)
class InvernaderoAdmin(admin.ModelAdmin):
    list_display = ('invernadero_id','nombre','ciudad','usuario','activo')

@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    list_display = ('sensor_id','codigo_sensor','tipo','invernadero','estado')

@admin.register(Lectura)
class LecturaAdmin(admin.ModelAdmin):
    list_display = ('lectura_id','sensor','tipo_medicion','valor','fecha_hora')

@admin.register(Alerta)
class AlertaAdmin(admin.ModelAdmin):
    list_display = ('alerta_id','invernadero','nivel','fecha_hora','leida','resuelta')
