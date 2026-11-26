"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:
# Dicionário com 3 membros
equipe = {
    1: "Gerente",
    2: "Técnico",
    3: "Programador"
}

# Solicitar matrícula
matricula = int(input("Digite a matrícula: "))

# Verificar matrícula
if matricula in equipe:
    print("Cargo cadastrado:", equipe[matricula])
else:
    print("Matrícula não encontrada!")