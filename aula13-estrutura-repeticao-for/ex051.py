"""
Desenvolva um programa que leia o primeiro termo e a razão de uma PA.
No final, mostre os 10 primeiros termos dessa progressão.
"""

cont = 1

primeiro_termo = int(input('Informe o primeiro termo da PA: '))
razao = int(input('Informe a razão da PA: '))

decimo_termo = primeiro_termo + (10 - 1) * razao

for i in range(primeiro_termo, decimo_termo + 1, razao):
    print(f'{cont}º termo: {i}')
    cont += 1
