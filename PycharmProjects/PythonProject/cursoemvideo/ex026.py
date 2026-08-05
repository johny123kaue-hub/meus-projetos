algo = str(input('Digite algo: ')).upper().strip()
print('A letra A apareceu na posição {}'.format(algo.count('A')))
print('E a primeira vez que ela apareceu foi na posição {}'.format(algo.find('A')+1))
print('E a ultima vez que ela aparece na posição {}'.format(algo.rfind('A')+1))
