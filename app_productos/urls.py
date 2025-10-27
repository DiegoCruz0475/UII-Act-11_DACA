from django.urls import path
from . import views

app_name = 'app_productos' # Define el nombre de la aplicación para URLS

urlpatterns = [
    # URLs para Productos
    path('', views.listar_productos, name='listar_productos'),
    path('productos/', views.listar_productos, name='listar_productos'),
    path('productos/<int:pk>/', views.detalle_producto, name='detalle_producto'),
    path('productos/crear/', views.crear_producto, name='crear_producto'),
    path('productos/editar/<int:pk>/', views.editar_producto, name='editar_producto'),
    path('productos/borrar/<int:pk>/', views.borrar_producto, name='borrar_producto'),

    # URLs para Proveedores
    path('proveedores/', views.listar_proveedores, name='listar_proveedores'),
    path('proveedores/<int:pk>/', views.detalle_proveedor, name='detalle_proveedor'),
    path('proveedores/crear/', views.crear_proveedor, name='crear_proveedor'),
    path('proveedores/editar/<int:pk>/', views.editar_proveedor, name='editar_proveedor'),
    path('proveedores/borrar/<int:pk>/', views.borrar_proveedor, name='borrar_proveedor'),
]