from datetime import date
ano = int(input('Digite o ano de nascimento do atleta: '))
idade = date.today().year - ano
print('O atleta tem {} anos.'.format(idade))
if idade <= 9:
    print('Classificação: Mirin ')
elif idade > 9 and idade <= 13 :
    print('Classificação: infantil ')
elif idade > 14 and idade <= 19 :
    print('Classificação: Junior ')
else:
    print('Classificação: Senior ')