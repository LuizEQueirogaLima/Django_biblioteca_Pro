from django.contrib import admin
from .models import Livro, Emprestimo


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'estoque_total', 'quantidade_alugada')
    search_fields = ('titulo',)
    
    
@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = ('usuario','livro','data_saida')
    list_filter = ('data_saida',)
    search_fields = ('usuario__username','livro__titulo')