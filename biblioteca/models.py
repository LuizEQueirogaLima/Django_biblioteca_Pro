from django.db import models
from django.contrib.auth.models import User

class Livro(models.Model):
    # Cria um campo de id 
    titulo = models.CharField(max_length=200, verbose_name="Título do Livro")
    estoque_total = models.IntegerField(default=0, verbose_name="Estoque Total")
    quantidade_alugada = models.IntegerField(default=0, verbose_name="Quantidade Alugada")

    # Passa O livro para uma forma visual no sistema.
    def __str__(self):
        disponiveis = self.estoque_total - self.quantidade_alugada
        return f"{self.titulo} (Disponíveis: {disponiveis})"
    
class Emprestimo(models.Model):
    
    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    
    data_saida = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.usuario.username} alugou {self.livro.titulo} em {self.data_saida}"