#verificador ded maioridade
from datetime import date
atual = date.today().year
totmenor = 0
totmaior = 0
for pessoa in range(1, 8):
    nasc = int(input('Em que ano a {}° nasceu? : '.format(pessoa)))
    idade = atual - nasc
    if idade <= 18:
        totmenor += 1
    else:
        totmaior += 1
print('Ao todo tivemos {} pessoas maiores de idade'.format(totmaior))
print('E tambem tivemos {} menores de idade'.format(totmenor))