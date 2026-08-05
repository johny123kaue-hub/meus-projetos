#leitor de sexo em while
sexo = str(input('Digite seu sexo: [M/F] ')).upper().strip()[0]
while sexo not in 'MF':
    sexo = str(input('Dados invalidos digite seu sexo de novo: [M/F] ')).upper().strip()[0]
print('Sexo {} registrado com sucesso e você é {}'.format(sexo))
