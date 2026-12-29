# Refatore o exercício 02 atribuindo variáveis
"""nome = input("Digite seu nome: ")
tamanho = len(nome)
print(tamanho)
"""

# DESAFIO

# O programa deve começar solicitando ao usuário que insira seu nome.

nome = input("digite seu nome: ")

# Em seguida, o programa deve pedir ao usuário para inserir o valor do seu salário. Considere que este valor pode ser um número decimal.

salario = float(input("digite o valor do seu salário: "))

# Depois, o programa deve solicitar a porcentagem do bônus recebido pelo usuário, que também pode ser um número decimal.

bonus = float(input("Digite o bõnus recebido"))

# O cálculo do KPI do bônus de 2024 é de 1000 + salario * bônus

bonus_final = 1000 + salario + bonus

#Finalmente, o programa deve imprimir uma mensagem no seguinte formato: "Olá [nome], o seu valor bônus foi de 5000".
print(bonus_final)
print(f"{nome}, seu salario é {salario} e seu bonus é {bonus_final}")





