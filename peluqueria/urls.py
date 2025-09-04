
from django.contrib import admin
from django.urls import path, include

from applications.empleados.views import lista_empleados
from applications.clientes.views import lista_clientes
from applications.servicios.views import lista_servicios
from applications.turnos.views import lista_turnos


urlpatterns = [
    path('admin/', admin.site.urls),
    #path('', include('applications.empleados.urls')),

    path('empleados/', lista_empleados, name='lista_empleados'),
    path('clientes/', lista_clientes, name='lista_clientes'),
    path('servicios/', lista_servicios, name='lista_servicios'),
    path('turnos/', lista_turnos, name='lista_turnos'),
]
