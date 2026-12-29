# Refatore o exercício 02 atribuindo variáveis
"""nome = input("Digite seu nome: ")
tamanho = len(nome)
print(tamanho)
"""

# DESAFIO
nome = input("digite seu nome: ")
salario = float(input("digite o valor do seu salário: "))
bonus = float(input("Digite o bõnus recebido"))
bonus_final = 1000 + salario + bonus
print(bonus_final)
print(f"{nome}, seu salario é {salario} e seu bonus é {bonus_final}")
