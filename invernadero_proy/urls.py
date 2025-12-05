"""
URL configuration for invernadero_proy project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from monitor.views import (
    UsuarioViewSet, InvernaderoViewSet, SensorViewSet,
    LecturaViewSet, AlertaViewSet, login_view
)

# Rutas del CRUD
router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet)
router.register(r'invernaderos', InvernaderoViewSet)
router.register(r'sensores', SensorViewSet)
router.register(r'lecturas', LecturaViewSet)
router.register(r'alertas', AlertaViewSet)

# links normales
urlpatterns = [
    path('admin/', admin.site.urls),

    path('', login_view, name='login'),
    path('monitor/', include('monitor.urls')), 
    path('monitor/api/', include(router.urls)),
]
