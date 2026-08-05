'''n = int(input('digite a tabuada: '))
for c in range(1, 11):
    print('{} x {} = {}'.format(n, c, n * c))'''
n = 0
while True :
    num = int(input('(para encerrar digite um numero negativo) digite qual tabuada: '))
    if num < 0:
        break
    for n in range(1, 11):
        print(f'{num} x {n} = {num * n}')
print('fim')