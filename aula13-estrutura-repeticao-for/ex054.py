"""
Crie um programa que leia o ano de nascimento de sete pessoas.
No final, mostre quantas pessoas ainda não atingiram a maioridade
e quantas já são maiores.
"""

from datetime import date

quant_maiores_idade = 0
quant_not_maiores_idade = 0
ano_atual = date.today().year

for i in range(0, 7):
    ano_nascimento = int(input(f'Informe o ano de nascimento da {i + 1}º pessoa: '))

    idade = ano_atual - ano_nascimento

    if idade >= 18:
        quant_maiores_idade += 1

    elif idade < 18 and idade >= 0:
        quant_not_maiores_idade += 1

print(f'Quantidade de Maiores de Idade: {quant_maiores_idade}')
print(f'Quantidade de Menores de Idade: {quant_not_maiores_idade}')
