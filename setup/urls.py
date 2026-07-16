from django.contrib import admin
from django.urls import path
from biblioteca import views 

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', views.lista_livros, name='lista_livros'),
]