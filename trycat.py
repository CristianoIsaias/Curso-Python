numero = int(input("Digite um numero: "))
numero1 = int(input("Digite um numero: "))
try:
    r = numero / numero1
    print(r)
except ZeroDivisionError:
    print('O valor de r não pode ser zero')
except ValueError:
    print('Digite um numero inteiro')
except:
    print('Insira o valor correto.')
print('Fim do programa')