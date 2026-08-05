from time import sleep
carro = float(input('Digite a velocidade do carro: '))
print('PROCESSANDO...')
sleep(3)
if carro > 80 :
    print('Multado, dirija com segurança seu acefalo ')
    multa = (carro - 80) * 7
    print('O limite era de 80 km/h agora toma sua multa de R$ {:.2f}'.format((carro- 80) * 7))
elif carro <= 80 :
    print('PARABENSSS voce não foi multado continue assim ')
print('Tenha um bom dia e dirija com cuidado!')