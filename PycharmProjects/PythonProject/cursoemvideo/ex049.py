#tabuada 2.0
from time import sleep
n = int(input('digite a tabuada: '))
for c in range(1, 11):
    print('{} x {} = {}'.format(n, c, n * c))