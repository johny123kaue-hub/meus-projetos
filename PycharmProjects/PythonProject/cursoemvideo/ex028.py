from random import randint
from time import sleep
computador = randint(0, 2)
print('-=-' * 20)
print('Vou pensar em um numero entre 0 e 5') #faz o joigador escolher o numero
print('-=-' * 20)
jogador = int(input('Em que numumero eu pensei? ')) # jogador adivinha
print('PROCESSANDO...')
sleep(1)
if jogador == computador:
    print('Você ganhou, PARABENS!')
else:
    print('GANHEI!, Eu pensei no numero {} e não no {}'.format(computador, jogador))
