#leito de peso
maior = 0
menor = 0
for p in range(1, 6):
    peso = float(input('quantos KG a {}° pessoa esta? : '.format(p)))
    if p == 1:
        maior = p
        menor = p
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('O maior peso lido foi de {}KG'.format(maior))
print('O menor peso lido foi de {}KG'.format(menor))
