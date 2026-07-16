from django.shortcuts import render
from .models import Livro

def lista_livros(request):
    # Pega os livros cadastrados no banco de dados
    meus_livros = Livro.objects.all()
    
    # Manda os dados para o arquivo .html
    return render(request, 'biblioteca/lista_livros.html', {'livros': meus_livros})