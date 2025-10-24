P = int(input('Digite o termo P: '))
R = int(input('Digite o termo R: '))
Q = int(input('Digite o termo Q: '))
Termos = []
a = 0
while a < Q - 1:
    print(P, end=', ')
    P = P+R
    Termos.append(P)
    a += 1
print('\nLista resultante')
print(Termos)
print('\nFim do Programa')