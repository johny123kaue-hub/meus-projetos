n = int(input('digite um numero inteiro: '))
print('''Escolha uma das base de conversao: 
[ 1 ] converter para BINARIO 
[ 2 ] converter para OCTAL 
[ 3 ] converter para HEXADECIMAL ''')
opção = input(print('sua opção:'))
if opção == '1':
    print('{} convertido para BINARIO é {}'.format(n, bin(n)[2:]))
elif opção == '2':
    print('{} convertido para OPCTAL é {}'.format(n, oct(n)[2:]))
elif opção == '3':
    print('{} convertido para HEXADECIMAL é {}'.format(n, hex(n)[2:]))