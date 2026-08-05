salario = float(input('Qual do funcionario salario? R$'))
novo = salario + (salario * 15 / 100)
print('O salario desse funcionario com 15% de aumento passa de R${:.2f} para R${:.2f}.'.format(salario, novo))