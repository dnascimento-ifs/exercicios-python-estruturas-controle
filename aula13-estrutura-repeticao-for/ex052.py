"""
Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.
"""

divisoes = 0

num = int(input('Informe um valor: '))

for i in range(1, num + 1):
    if num % i == 0:
        print(f'\033[93m{i}\033[m', end=' ')
        divisoes += 1
    else:
        print(f'\033[91m{i}\033[m', end=' ')

print()

if divisoes <= 2:
    print(f'{num} é PRIMO')
else:
    print(f'{num} NÃO é PRIMO')
