from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from biblioteca import views 

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', views.lista_livros, name='lista_livros'),
    
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('cadastro/', views.cadastro_usuario, name ='cadastro'),
    path('alugar/<int:livro_id>/', views.alugar_livro, name='alugar_livro'),
    
]