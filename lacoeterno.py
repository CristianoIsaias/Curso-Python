
listvalores = []
valor = int(input('Digite um valor: '))
while valor != 0:
    listvalores.append(valor)
    valor = int(input('Digite um valor: '))
print('\nResutado: ')
print(listvalores)
print(f'A lista contém {len(listvalores)} elementos.')