from random import randint
from time import sleep
computador = randint(1, 6)
print('Vou pensar em um numero entre 0 e 5')
print('Tente adivinhar o numero que eu pensei')
acertou = False
palpites = 0
while not acertou:
    jogador = int(input('Em que numero eu pensei? '))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... Tente novamente!')
        elif jogador > computador:
            print('Menos... Tente novamente!')
print('acertou em {} palpites PARABÉNS'.format(palpites))
