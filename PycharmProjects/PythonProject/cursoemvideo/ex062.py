'''from time import sleep
primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
termo = primeiro
cont = 1

while cont <= 10:
    sleep(0.5)
    print('{} -> '.format(termo), end='')
    termo += razao
    cont += 1

while True:
    sleep(0.5)
    print('PAUSA')
    resposta = str(input('Deseja continuar? [S/N]: ')).upper()

    if resposta == 'S':
        for i in range(5):
            sleep(0.5)
            print('{} -> '.format(termo), end='')
            termo += razao

    else:
        print('Ate mais')
        break

print('Fim Do Programa')'''

print('Gerador de PA para finalizar o programa digite 0')
primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
termo = primeiro
cont = 1
total = 0
mais = 10

while mais != 0:
    total += mais

    while cont <= total:
        print('{} -> '.format(termo), end='')
        termo += razao
        cont += 1

    print('PAUSA')
    mais = int(input('Quantos termos você quer mostrar? '))

print('Progresão finalizada com {} termos mostrados.'.format(total))