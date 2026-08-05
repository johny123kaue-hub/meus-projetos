salario = float(input('Digite seu salario: '))
if salario <= 1250:
    novo_salario = salario + (salario * 15 / 100)
else:
    novo_salario = salario + (salario * 10 / 100)
print('Seu salario passa de R${:.2f} para R${:.2f}.'.format(salario, novo_salario))
