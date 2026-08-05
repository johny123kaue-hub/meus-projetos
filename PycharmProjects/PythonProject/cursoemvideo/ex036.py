#perguntas
casa = float(input('Qual o valor da sua casa: R$'))
salario = float(input('Qual o salario do comprador? '))
ano = int(input('Em quantos anos de financiamento? '))
prestacao = casa / (salario * 12)
minimo = salario * 30 / 100
print('Para pagar uma casa de R${:.2f} em {} anos'.format(casa, ano), end=' ')
print('A prestação sera de R${:.2f}'.format(prestacao))
if prestacao <= minimo:
    print('Emprestimo aprovado!')
else:
    print('Emprestimo reprovado!')
