from random import randint

list = []
Qtde = int(input('Digite quantidade:  '))
for i in range(Qtde):
    a = randint(1,20)
    list.append(a)
print(list)
x = 1
while x > 0:
  x = int(input('Digite x: '))
  c = list.count(x)
  if x in list:
        print(f'há {c} ocorrências de {x} na lista.')
  else:
      print(f'{x} não está na lista.')
print('Fim do programa.')










