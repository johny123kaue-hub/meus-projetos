from random import randint
itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0, 2)
print('''Suas opções:]
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA''')
jogador = int(input('Qual a sua jogada? '))
print('O computador escolheu {}'.format(itens[computador]))
print('O jogador escolheu {}'.format(itens[jogador]))
if computador == 0:
#pedra
    if jogador == 0:
        print('EMPATE')
    elif computador == 1:
        print('COMPUTADOR VENCE')
    elif computador == 2:
        print('JOGADOR VENCE')
if computador == 1:
#papel
    if jogador == 0:
        print('COMPUTADOR VENCE')
    elif computador == 1:
        print('EMPATE')
    elif computador == 2:
        print('JOGADOR VENCE')
if computador == 2:
#tesoura
    if jogador == 0:
        print('COMPUTADOR VENCE')
    elif computador == 2:
        print('EMPATE')
    elif computador == 1:
        print('JOGADOR VENCE')
