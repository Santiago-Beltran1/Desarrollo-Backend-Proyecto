from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'api/usuarios', views.UsuarioViewSet, basename='usuario')
router.register(r'api/invernaderos', views.InvernaderoViewSet, basename='invernadero')
router.register(r'api/sensores', views.SensorViewSet, basename='sensor')
router.register(r'api/lecturas', views.LecturaViewSet, basename='lectura')
router.register(r'api/alertas', views.AlertaViewSet, basename='alerta')


urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),

    path('', views.panel, name='panel'),
    path('usuarios/', views.usuarios_template, name='usuarios'),
    path('invernaderos/', views.invernaderos_template, name='invernaderos'),
    path('sensores/', views.sensores_template, name='sensores'),
    path('lecturas/', views.lecturas_template, name='lecturas'),
    path('alertas/', views.alertas_template, name='alertas'),
]
