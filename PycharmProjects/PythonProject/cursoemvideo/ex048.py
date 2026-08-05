#soma de impares multiplos de tres
soma = 0
for c in range(1, 501, 2):
    if c % 3 == 0:
        soma = soma + c
print('A soma de todos os valore multipols de 3 ate 500 é {}'.format(soma))
