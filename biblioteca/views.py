from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import Livro,Emprestimo
from django.shortcuts import get_object_or_404




def cadastro_usuario(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        
        if form.is_valid():
            form.save()
            
            return redirect('login')
        
    else:
        form = UserCreationForm()
        
    return render(request, 'biblioteca/cadastro.html',{'form': form})
@login_required
def lista_livros(request):
    # Pega os livros cadastrados no banco de dados
    meus_livros = Livro.objects.all()
    
    # Manda os dados para o arquivo .html
    return render(request, 'biblioteca/lista_livros.html', {'livros': meus_livros})
@login_required
def alugar_livro(request,livro_id):
    
    if request.method== 'POST':
        
        livro=get_object_or_404(Livro, id = livro_id)
        
        if livro.estoque_total > livro.quantidade_alugada:
            Emprestimo.objects.create(livro=livro, usuario=request.user)
            
            livro.quantidade_alugada += 1
            livro.save()
            
    return redirect('lista_livros')


