"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:
# Criar dois conjuntos de estudantes
alunos_web = {"Ana", "Pedro", "Lucas", "Maria"}
alunos_banco = {"Pedro", "Maria", "João", "Carlos"}

# Calcular a interseção
intersecao = alunos_web & alunos_banco

# Calcular a diferença
diferenca = alunos_web - alunos_banco

# Exibir resultados
print("Alunos nas duas disciplinas:", intersecao)
print("Alunos apenas de Web:", diferenca)