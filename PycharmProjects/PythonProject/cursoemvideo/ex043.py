import time
peso = float(input('Digite o seu peso: '))
altura = float(input('Digite sua altura: '))
imc = peso / (altura **2)
print('Calculando...')
time.sleep(2)
if imc < 20:
    print('O imc dessa pessoa é {:.1f}'.format(imc))
if imc < 18.5:
    print('você esta abaixo do peso')
    print('O imc dessa pessoa é {:.1f}'.format(imc))
elif imc > 18.5 and imc < 25:
    print('Você esta no peso ideal')
    print('O imc dessa pessoa é {:.1f}'.format(imc))
elif imc > 25 and imc < 30:
    print('Você esta com sobre peso')
    print('o imc desse gordinho é {:.1f}'.format(imc))
elif imc > 30 and imc < 40:
    print('Você esta com obesidade')
    print('O imc desse gordo é {:.1f}'.format(imc))
else:
    print('Você esta com obesidade morbida')
    print('Cuidado!')
    print('O imc desse imenso é {:.1f}'.format(imc))