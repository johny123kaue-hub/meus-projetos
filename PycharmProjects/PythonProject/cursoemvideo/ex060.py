'''from math import factorial
n = int(input('Digite um numero para calcular o fatorial: '))
f = factorial(n)
print('O fatorial de {} é {}'.format(n, f))'''
from math import factorial
from time import sleep
n = int(input('Digite um numero para calcular o fatorial: '))
c = n
f = 1
print('Calculando {}!'.format(n))
sleep(0.5)
while c > 0:
    print('{} '.format(c), end='')
    print(' x ' if c > 1 else ' = ', end='')
    f *= c
    c -= 1
print('{}'.format(f))
