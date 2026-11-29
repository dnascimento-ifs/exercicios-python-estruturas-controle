"""
Faça um programa que leia o peso de cinco pessoas. No final, mostre
qual foi o maior e o menor peso lidos.
"""

maior_peso = 0
menor_peso = 0

for i in range(0, 5):
    peso = float(input(f'Informe o peso da {i + 1}º pessoa: '))

    if i == 0:
        maior_peso = peso
        menor_peso = peso

    else:
        if maior_peso < peso:
            maior_peso = peso

        if menor_peso > peso:
            menor_peso = peso

print(f'O maior peso foi {maior_peso}')
print(f'O maior peso foi {menor_peso}')
