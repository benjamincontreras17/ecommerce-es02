from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def index(request):
    productos = Producto.objects.select_related('categoria').all()
    categorias = Categoria.objects.all()
    return render(request, 'tienda/index.html', {'productos': productos, 'categorias': categorias})

def por_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    productos = categoria.productos.all()
    categorias = Categoria.objects.all()
    return render(request, 'tienda/categoria.html', {'categoria': categoria, 'productos': productos, 'categorias': categorias})

def detalle(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    categorias = Categoria.objects.all()
    return render(request, 'tienda/detalle.html', {'producto': producto, 'categorias': categorias})


# Create your views here.
