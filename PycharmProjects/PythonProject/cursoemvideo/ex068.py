'''from random import randint

v = 0

while True:
   jogador = int(input('Digite um valor: '))
   computador = randint(0, 11)
   total = jogador + computador
   tipo = ' '

   while tipo not in 'PpIi':
        tipo = str(input(f'par ou impar? [P/I] ')).strip().upper()[0]

   print(f'Você jogou {jogador} e o computador {computador} e o total = {total}')

   if tipo == 'P':
       if total % 2 == 0:
           print('voce vence')
           v += 1
       else:
            print('voce perdeu')
            break

   elif tipo == 'I':
       if total % 2 == 1:
            print('voce vence')
            v += 1
        else:
            print('voce perdeu')
            break

   print('Vamos jogar novamente...')
print(f'GAMER OVER!!!, você venceu {v} vezes ')'''
from random import randint

v = 0

while True:
    jogador = int(input('Digite um valor: '))
    computador = randint(0, 11)
    total = jogador + computador
    tipo = ' '

    while tipo not in 'PpIi':
        tipo = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]

    print(f'Você jogou {jogador} e o computador {computador} e o total = {total}')

    if tipo == 'P':
        if total % 2 == 0:
            print('Você venceu')
            v += 1
        else:
            print('Você perdeu')
            break

    elif tipo == 'I':
        if total % 2 == 1:
            print('Você venceu')
            v += 1
        else:
            print('Você perdeu')
            break

    print('Vamos jogar novamente...')

print(f'GAME OVER!!! Você venceu {v} vezes')