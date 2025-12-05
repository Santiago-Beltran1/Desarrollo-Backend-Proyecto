from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
from .models import Usuario, Invernadero, Sensor, Lectura, Alerta
from .serializer import UsuarioSerializer, InvernaderoSerializer, SensorSerializer, LecturaSerializer, AlertaSerializer
from django.contrib.auth.models import User
from django.contrib import messages

# CRUD
class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class InvernaderoViewSet(viewsets.ModelViewSet):
    queryset = Invernadero.objects.all()
    serializer_class = InvernaderoSerializer

class SensorViewSet(viewsets.ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

class LecturaViewSet(viewsets.ModelViewSet):
    queryset = Lectura.objects.all()
    serializer_class = LecturaSerializer

class AlertaViewSet(viewsets.ModelViewSet):
    queryset = Alerta.objects.all()
    serializer_class = AlertaSerializer

@login_required(login_url='/monitor/login/')
def panel(request):
    return render(request, 'monitor/panel.html')

def crud_template_view(request, model_class, template_name, fk_fields=None):
    """
    Vista genérica CRUD para templates.
    fk_fields: dict {campo_relacion: queryset} para select en form
    """
    if request.method == 'POST':
        data = request.POST.dict()
        data.pop('csrfmiddlewaretoken', None)  # eliminar token CSRF del dict

        if fk_fields:
            for fk, qs in fk_fields.items():
                fk_id = data.pop(fk, None)
                if fk_id:  # solo asigna si hay valor
                    data[fk] = qs.get(pk=int(fk_id))
                else:
                    data[fk] = None  # permite que sea nulo si el modelo lo permite

        model_class.objects.create(**data)
        return redirect(template_name)
    
    objetos = model_class.objects.all()
    context = {'objetos': objetos}
    if fk_fields:
        context.update(fk_fields)
    return render(request, f'monitor/{template_name}.html', context)

@login_required(login_url='/monitor/login/')
def usuarios_template(request):
    return crud_template_view(request, Usuario, 'usuarios')

@login_required(login_url='/monitor/login/')
def invernaderos_template(request):
    return crud_template_view(
        request,
        Invernadero,
        'invernaderos',
        fk_fields={'usuario': Usuario.objects.all()}
    )

@login_required(login_url='/monitor/login/')
def sensores_template(request):
    return crud_template_view(
        request,
        Sensor,
        'sensores',
        fk_fields={'invernadero': Invernadero.objects.all()}
    )

@login_required(login_url='/monitor/login/')
def lecturas_template(request):
    return crud_template_view(
        request,
        Lectura,
        'lecturas',
        fk_fields={'sensor': Sensor.objects.all()}
    )

@login_required(login_url='/monitor/login/')
def alertas_template(request):
    return crud_template_view(
        request,
        Alerta,
        'alertas',
        fk_fields={
            'invernadero': Invernadero.objects.all(),
            'sensor': Sensor.objects.all(),
            'usuario_destino': Usuario.objects.all(),
            'lectura': Lectura.objects.all()  # manejo seguro FK lectura
        }
    )

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            next_url = request.GET.get('next', 'panel')
            return redirect(next_url)
        else:
            messages.error(request, "Usuario o contraseña incorrectos")
    return render(request, 'monitor/login.html')

@login_required(login_url='/monitor/login/')
def logout_view(request):
    logout(request)
    return redirect('login')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, "Las contraseñas no coinciden")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "El usuario ya existe")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "Usuario registrado correctamente")
            return redirect('login')
    return render(request, 'monitor/register.html')
