from django.contrib import admin # importa el módulo admin
from django.urls import path,include # importa las funciones path e include
from productos.views import inicio   # importa la vista de inicio

urlpatterns = [
   path('admin/', admin.site.urls), # ruta para el panel de administración
   path('', inicio, name='inicio'), #ruta para la página de inicio
   path('productos/', include('productos.urls')),  # ruta para las vistas de productos
]
