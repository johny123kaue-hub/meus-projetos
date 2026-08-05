from datetime import date
atual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = atual - nasc
print('Quem nasceu em {} tem {} anos em {}.'.format(nasc,idade,atual))
if idade == 18:
    print('Você tem que se alistar imediatamente!')
elif idade <18:
    saldo = 18 - idade
    print('Ainda faltam {} anos.'.format(saldo))
elif idade >18:
    saldo = idade - 18
    print('Você ja passou {} anos de se alistar.'.format(saldo))