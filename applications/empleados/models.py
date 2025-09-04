from django.db import models
from datetime import date

from applications.servicios.models import Servicios

# Create your models here.

class Empleado(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField('Fecha de Nacimiento', default='2000-01-01')
    puesto = models.ForeignKey(Servicios, on_delete=models.CASCADE)
    email = models.EmailField('Email',max_length=100)
    telefono= models.IntegerField('Telefono', max_length=15, null=True, blank=True)
    domicilio = models.CharField('Domicilio', max_length=100, null=True, blank=True)

    def __str__(self):
        return f' {self.nombre} {self.apellido} - {self.puesto}'

    def edad(self):
        today = date.today()
        return today.year - self.fecha_nacimiento.year - ((today.month, today.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day))


