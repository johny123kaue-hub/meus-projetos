resp = 'Ss'
soma = quant = media = 0

while resp in 'Ss':
    num = int(input('Digite um numero: '))
    soma += num
    quant += 1

    if quant == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num

    resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
media = soma / quant
print('Você digitou {} numeros e a media entre eles foi de {:.2f}'.format(quant, media))
print('o maior numero foi {} e o menor numero foi {}'.format(maior, menor))
