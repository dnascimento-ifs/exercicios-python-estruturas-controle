"""
Refaça o DESAFIO 009, mostrando a tabuada de um número que o usuário
escolher, só que agora utilizando um laço for.
"""

num = int(input('Informe um número: '))

print('=' * 20)
print(f'{f"TABUADA DO {num}":-^20}')
print('=' * 20)

for i in range(1, 11, 1):
    print(f'{f"{num} x {i:>2} = {num * i:>3}":^20}')
    
print('=' * 20)
