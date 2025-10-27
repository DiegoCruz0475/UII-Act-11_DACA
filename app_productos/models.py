from django.db import models

class Proveedor(models.Model):
    # Django automáticamente añade un campo 'id' autoincremental como clave primaria
    nombre = models.CharField(max_length=100, help_text="Nombre del proveedor o empresa")
    direccion = models.CharField(max_length=200, blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    correo = models.EmailField(max_length=100, blank=True, null=True)
    tipo_suministro = models.CharField(max_length=100, help_text="Ej: Metales preciosos, gemas, fornituras")

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"

class Producto(models.Model):
    # Django automáticamente añade un campo 'id' autoincremental como clave primaria
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50, help_text="Ej: Anillo, Collar, Pendientes, Pulsera")
    material = models.CharField(max_length=100, help_text="Ej: Oro, Plata, Platino, Diamante, Esmeralda")
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    foto = models.ImageField(upload_to='img_productos/', blank=True, null=True)
    
    # Relación con Proveedor (un producto puede tener un proveedor)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, related_name='productos', blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.tipo})"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"