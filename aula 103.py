#Validador de cpf feito por Giovane Vicente

cpf_enviado=str(input('Digite seu CPF: ')).replace('.','').replace('-','')
print('='*30)
mls=cpf_enviado[0]*len(cpf_enviado)
verif=True if mls == cpf_enviado else False
if verif == True:
    print(f'Cpf inserido: {cpf_enviado}')
    print('Cpf inválido, digite um CPF válido')
    raise SystemExit
nv1=int(cpf_enviado[9])
nv2=int(cpf_enviado[10])
cont = 10
valor = soma = 0
for n in range(9):
    cpf_enviado_n=int(cpf_enviado[n])
    valor=cpf_enviado_n*cont
    soma+=valor
    cont-=1
soma*=10
rdiv=soma%11
convert=rdiv if rdiv<=9 else 0
n1=convert
verif_1 = True if n1==nv1 else False
if verif_1 == False:
    print(cpf_enviado,'é inválido')
    raise SystemExit
cont=11
soma=0
for n in range(10):
    cpf_enviado_n=int(cpf_enviado[n])
    valor=cpf_enviado_n*cont
    soma+=valor
    cont-=1
soma*=10
rdiv=soma%11
convert=rdiv if rdiv<=9 else 0
n2=convert
verif_2 = True if n2==nv2 else False
if verif_2 == False:
    print(cpf_enviado,'é inválido')
    raise SystemExit
cpf_calculado=f'{cpf_enviado[:9]}{n1}{n2}'
print(f'O calculo resultou no CPF: {cpf_calculado}')
print(f'O CPF enviado foi: {cpf_enviado}')
if cpf_enviado == cpf_calculado:
    print(f'Logo o CPF: {cpf_enviado} é válido')