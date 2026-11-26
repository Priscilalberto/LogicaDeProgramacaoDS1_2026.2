"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:
# Lista com itens duplicados
itens = ["Caderno", "Caneta", "Lápis", "Caneta", "Caderno"]

# 1. Eliminar duplicatas usando set
itens_unicos = set(itens)

print("Itens únicos:", itens_unicos)

# Dicionário do laboratório
inventario = {
    "Caderno": 10,
    "Caneta": 5,
    "Lápis": 8
}

# 2. Consultar chaves usando get()
print("Quantidade de canetas:", inventario.get("Caneta", 0))
print("Quantidade de borrachas:", inventario.get("Borracha", 0))