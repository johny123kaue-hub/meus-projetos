#leitor de idade sexo e nome
somaidade = 0
mediaidade = 0
maioridadehomem = 0
nomehomem = ''
totmulher20 = 0
for p in range(1, 5):
    print('----{}° PESSOA'.format(p))
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).upper()
    somaidade += idade
    if p == 1 and sexo in 'Mm':
        maioridadehomem = idade
        nomehomem = nome
    if sexo in 'Mm' and idade > maioridadehomem:
        maioridadehomem = idade
        nomehomem = nome
    if sexo in 'Ff' and idade < 20:
        totmulher20 += 1
mediaidade = somaidade / 4
print('A media de idade do grupo é de {} anos'.format(mediaidade))
print('O homem mais velho tem {} anos e se chama {}'.format(maioridadehomem, nomehomem))
print('Ao todo são {} mulheres com menos de 20 anos'.format(totmulher20))