
Codigos = [183,117,121,135,161,189,200,204,216]
lista = []
print('Alternativa com if clássico')
for codigo in Codigos:
    if 120 <= codigo and codigo <= 200:
        lista.append(codigo)
print(f'    \n\nCódigos filtrados --> {lista}')

lista = []
print(f'    \n\nAlternativa com if de unica linha -->{lista}')
for codigo in Codigos:
        lista.append(codigo)if 120 <= codigo and codigo <= 200 else 0
print(f'    Códigos filtrados --> {lista}')