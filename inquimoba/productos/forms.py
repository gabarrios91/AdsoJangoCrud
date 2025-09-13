from django import forms #importamos el modulo forms de Django
from .models import Producto # Importamos el modelo Producto

class ProductoForm(forms.ModelForm): # Creamos un formulario basado en el modelo Producto
   class Meta:  
       model = Producto     # Especificamos el modelo asociado al formulario
       fields = ['nombre', 'descripcion', 'precio', 'cantidad_stock'] # Campos del modelo que se incluirán en el formulario
