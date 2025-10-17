from django.urls import path
from . import views

app_name = 'tienda'

urlpatterns = [
    path('', views.index, name='index'),
    path('categoria/<int:pk>/', views.por_categoria, name='por_categoria'),
    path('producto/<int:pk>/', views.detalle, name='detalle'),
]
