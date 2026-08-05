nt1 = float(input('Primeira nota: '))
nt2 = float(input('Segunda nota: '))
ntr = nt1 + nt2
ntr2 = ntr / 2
if ntr2 >= 6 :
    print('Aluno Aprovado.')
else :
    print('Aluno Reprovado.')
print('A nota desse aluno foi {} e madia para passar é 6 .'.format(ntr2))
