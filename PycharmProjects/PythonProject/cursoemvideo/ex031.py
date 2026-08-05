from time import sleep
viagem = int(input('Digite a distancia da viagem: '))
print('Você está prestes a começar uma viagem de {} KM'.format(viagem))
sleep(2)
if viagem <= 200 :
    preco = viagem * 0.50
    print('A sua viagem vai custar R${:.2f}'.format(preco))
else:
    preco = viagem * 0.45
    print('A sua viagem vai custar R${:.2f}'.format(preco))
print('Boa viagem')
