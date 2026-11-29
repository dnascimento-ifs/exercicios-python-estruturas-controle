"""
Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas.
No final do programa, mostre: a média de idade do grupo, qual é o nome
do homem mais velho e quantas mulheres têm menos de 20 anos.
"""

media_idade = 0
quant = 0
nome_homem_mais_velho = ''
quant_mulheres_menos20 = 0

for i in range(0, 5):
    nome = str(input(f'Informe o nome da {i + 1}º pessoa: ')).strip()
    idade = int(input(f'Informe a idade da {i + 1}º pessoa: '))
    sexo = str(input(f'Informe o sexo da {i + 1}º pessoa [M/F]: ')).upper().strip()

    media_idade = idade
    quant += 1

    if sexo == 'M':

        if i == 0:
            nome_homem_mais_velho = nome
            maior_idade = idade

        else:
            if idade > maior_idade:
                maior_idade = idade
                nome_homem_mais_velho = nome

    if sexo == 'F':

        if idade < 20:
            quant_mulheres_menos20 += 1

media_idade = media_idade / quant

print(f'Média de Idade: {media_idade:.2f}')
print(f'Nome do Homem Mais Velho: {nome_homem_mais_velho}')
print(f'Quantidade de mulheres com Menos de 20 anos: {quant_mulheres_menos20}')
