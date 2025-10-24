
listvalores = []
valor = int(input('Digite um valor: '))
while valor != 0:
    if valor not in listvalores:
      listvalores.append(valor)
    else:
        print(f'    Erro, o valor {valor} já está na lista.')
    valor = int(input('Digite um valor: '))
print('\nResutado: ')
print(listvalores)
print(f'A lista contém {len(listvalores)} elementos.')