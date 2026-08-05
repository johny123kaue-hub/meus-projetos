produto = float(input('Qual o valor do produto? R$'))
desconto = produto - (produto * 5 / 100)
print('Analisando...')
print('O seu produto que custava R${} com desconto de 5% custara R${:.2f}'.format(produto, desconto))