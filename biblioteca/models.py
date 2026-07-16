from django.db import models

class Livro(models.Model):
    # Cria um campo de id 
    titulo = models.CharField(max_length=200, verbose_name="Título do Livro")
    estoque_total = models.IntegerField(default=0, verbose_name="Estoque Total")
    quantidade_alugada = models.IntegerField(default=0, verbose_name="Quantidade Alugada")

    # Passa O livro para uma forma visual no sistema.
    def __str__(self):
        disponiveis = self.estoque_total - self.quantidade_alugada
        return f"{self.titulo} (Disponíveis: {disponiveis})"