from time import sleep
primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
termo = primeiro
cont = 1
while cont <= 10:
    sleep(0.5)
    print('{} -> '.format(termo), end='')
    termo += razao
    cont += 1
print('Fim Do Programa')
