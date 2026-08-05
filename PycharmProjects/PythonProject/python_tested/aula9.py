'''from time import sleep
c = 1
while c < 10:
    print(c)
    c += 1
    sleep(1)
print(c)
print('fim')'''
'''n = 1
while n != 0:
    n = int(input('digite um numero: '))
s = n / n
print('fim')'''
n = 1
par = impar = 0
print('Quando acabar os numeros digite 0 para finalizar o programa')
while n != 0:
    n = int(input('digite um numero: '))
    if n % 2 == 0:
        par += 1
    else:
        impar += 1
print('Voce digitou {} numeros pares e {} imapares '.format(par-1, impar))
print('lembrando que o zero nao conta, fim ')