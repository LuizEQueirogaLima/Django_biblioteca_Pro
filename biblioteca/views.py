from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .models import Livro

def cadastro_usuario(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        
        if form.is_valid():
            form.save()
            
            return redirect('login')
        
    else:
        form = UserCreationForm()
        
    return render(request, 'biblioteca/cadastro.html',{'form': form})

def lista_livros(request):
    # Pega os livros cadastrados no banco de dados
    meus_livros = Livro.objects.all()
    
    # Manda os dados para o arquivo .html
    return render(request, 'biblioteca/lista_livros.html', {'livros': meus_livros})
