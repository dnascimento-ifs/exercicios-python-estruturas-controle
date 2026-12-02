"""
Crie um programa que leia uma frase qualquer e diga se ela é um
palíndromo, desconsiderando os espaços. Exemplos de palíndromos:

APÓS A SOPA,
A SACADA DA CASA,
A TORRE DA DERROTA,
O LOBO AMA O BOLO,
ANOTARAM A DATA DA MARATONA.
"""

# Para facilitar a lógica da validação:
# - .stip()  - para tirar espaços no começo e no final
# - .upper() - para deixar toda a string em minúscula 
palavra = str(input('Informe uma palavra: ')).strip().upper()

# SOLUÇÃO SEM USO DE LAÇOS DE REPETIÇÃO
# PARA NÃO FUGIR DO FOCO DESSES EXERCÍCIOS.
#   palavra_invertida = palavra[::-1]
#   print(palavra_invertida)

# Com espaços no meio da string não passa na validação.
palavra_tratada = palavra.replace(' ', '')

# Preciso de uma lista para receber a filtragem de cada letra.
inversao = []

for p in range(0, len(palavra_tratada)):
    inversao.append(palavra_tratada[(len(palavra_tratada) - 1) - p])

# Permitir a validação, juntando as letras e deixando sem espaços
palavra_invertida = ''.join(inversao)

print(f'\"{palavra_tratada}\" invertida fica: \"{palavra_invertida}\"')

if palavra_tratada == palavra_invertida:
    print('É um PALÍNDROMO!')
else:
    print('NÃO é um PALÍNDROMO!')
