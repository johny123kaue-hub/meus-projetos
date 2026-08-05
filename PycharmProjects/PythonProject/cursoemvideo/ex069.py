
mulher20 = 0
homem = 0
maioridade = 0
while True:
    nome = str(input('Nome: '))
    sexo = ' '
    while sexo not in 'MF':
       sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]
    idade = int(input('Idade: '))
    if idade >= 18:
       maioridade += 1
    if sexo == 'M':
       homem += 1
    if sexo == 'F' and idade < 20:
       mulher20 += 1
    opcao = ' '
    while opcao not in 'SN':
       opcao = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if opcao == 'N':
        break
print(f'Total de pessoas com mais de 18 anos: {maioridade} ')
print(f'Total de homens cadastrados: {homem} ')
print(f'Total de mulheres com menos de 20 anos: {mulher20}')