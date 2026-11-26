"""
EXERCÍCIO 01: Lista de Monitores
Disciplina: Lógica de Programação com Python

ENUNCIADO:
1. Crie uma lista com o primeiro monitor: "Ryan Mesquita Damasceno".
2. Adicione 2 novos monitores com .append().
3. Demonstre a mutabilidade alterando o nome na posição 0.
4. Imprima a lista final.
"""

# TODO: Desenvolva o algoritmo abaixo:
# 1. Criar lista com o primeiro monitor
monitores = ["Ryan Mesquita Damasceno"]

# 2. Adicionar 2 novos monitores
monitores.append("Nathyan Silveira")
monitores.append("Yngrendh Isabelly")

# 3. Alterar o nome da posição 0
monitores[0] = "Zatanna Zatara"

# 4. Imprimir a lista final
print(monitores)