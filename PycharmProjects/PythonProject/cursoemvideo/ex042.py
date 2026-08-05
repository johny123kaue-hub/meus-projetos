print('-='*20)
print('\033[1;34;40mAnalizador de triagulos\033[m')
print('-='*20)
r1 = float(input('Digite o valor da primeira reta: ')),
r2 = float(input('Digite o valor da segunda reta: ')),
r3 = float(input('Digite o valor da terceira reta: ')),
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1:
    print('Os valores acima podem formar um triangulo', end=' ')
    if r1 == r2 == r3:
        print('EQUILATERO')
    elif r1 != r2 !=r3 != r1:
        print('ESCALENO')
    else:
        print('ISOSCELES')
else:
    print('Os valores acima nao podem formar um triangulo')
