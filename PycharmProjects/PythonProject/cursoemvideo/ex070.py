gasto = 0
produtobarato = 0
produto100 = 0
nomebarato = ''
menor = 0

while True:
    nome = str(input('nome do produto: '))
    valor = float(input('valor do produto: '))
    opcao = str(input('Quer continuar comprando? [S/N] ')).strip().upper()[0]
    gasto += valor

    if valor > 100:
       produto100 += 1

    if menor == 0 or valor < menor:
        menor = valor
        nomebarato = nome

    if opcao == 'N':
        break

print(f'O total gasto foi RS{gasto:.2f}')
print(f'{produto100} produtos custam mais de R$100 reais')
print(f'O produto mais barato foi {nomebarato} que custa RS:{menor:.2f}')