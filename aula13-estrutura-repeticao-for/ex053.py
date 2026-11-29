"""
Faça um programa que leia um número inteiro e diga se ele é ou não um
número primo.
"""

num = int(input('Informe um valor numérico inteiro: '))

quant_divs = 0

for i in range(1, num + 1):
    if num % i == 0:
        print(f'\033[93m{i}\033[m', end=' ')

        quant_divs += 1

    else:
        print(f'\033[91m{i}\033[m', end=' ')

print()

if quant_divs <= 2 and quant_divs > 0:
    print(f'{num} é \033[95mPRIMO\033[m')

else:
    print(f'{num} \033[91mNÃO É PRIMO\033[m')
