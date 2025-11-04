from django.db import models

class Marca(models.Model):
    nombre = models.CharField(max_length=100)
    pais_origen = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='marcas/', null=True, blank=True)
    fecha_creacion = models.DateField()

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    modelo = models.CharField(max_length=100)
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, related_name='productos')
    talla = models.DecimalField(max_digits=4, decimal_places=1)
    color = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)

    def __str__(self):
        return f"{self.modelo} ({self.marca.nombre})"
