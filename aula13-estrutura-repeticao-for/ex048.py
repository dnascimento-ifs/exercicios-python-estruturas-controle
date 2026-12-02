"""
Faça um programa que calcule a soma entre todos os números que são
múltiplos de três e que se encontram no intervalo de 1 até 500.
"""

soma = 0
quant_solicitados = 0

for i in range(1, 501, 2):
    if i % 3 == 0:
        soma += i
        quant_solicitados += 1

print(f'soma dos {quant_solicitados} solicitados é {soma}')
