n = int(input('Digite a quantidade: '))
lnega = []
lpos = []
for i in range(n):
    x = int(input(f'   Elemento {i}: '))
    if x >= 0:
        lpos.append(x)
    else:
        lnega.append(x)
print(f'\nLista de negativos: {lnega}, contém {len(lnega)} elementos')
print(f'\nLista de positivos: {lpos}, contém {len(lpos)} elementos')