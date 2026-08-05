print('===== JK STORE ======')
preço = int(input('Digite o valor da compra: R$'))
print('''FOMARMAS DE PAGAMENTO
[ 1 ] á vista no dinheiro
[ 2 ] á vista no cartao
[ 3 ] 2x no cartao
[ 4 ] 3x ou mais no cartao''')
opção = input('Qual a sua forma de pagamento? ')
if opção == 1:
    total = preço - (preço * 10 / 100)
    print('O valor da sua compra foi de R${:.2f}'.format(total))
elif opção == 2:
    total = preço - (preço * 5 / 100)
    print('O valor da sua compra foi de R${:.2f} '.format(total))
elif opção == 3:
    total = preço
    parcela = total / 2
    print('Sua compra sera parcelada em 2x de R$ {:.2f}'.format(parcela))
elif opção == 4:
    total = preço (preço * 20 / 100)
    totalparc = int(input('Quantas parcelas? '))
    parcela = total / totalparc
    print('Sua compra sera parecelada em {}x de R$ {:.2f}'.format(totalparc, parcela))
