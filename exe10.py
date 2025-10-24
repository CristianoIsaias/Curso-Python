
dolar = 5.50
euro = 6.38
iene = 27.58



didin = float(input('Informe quanto vocÊ tem na carteira: '))

valor = didin / dolar
valor1 = didin / euro
valor2 = didin / iene


print(' O valor de R$ {} reais, em dólar está custando {:1.2f} equivale há US$ {:.2f}'.format(didin,dolar,valor),'dolares')
print(' O valor de R$ {} reais, em euro está custando {:1.2f} equivale há € {:.2f}'.format(didin,euro,valor1),'euros')
print(' O valor de R$ {} reais, em euro está custando {:1.0f} equivale há JPY {:.2f}'.format(didin,iene,valor2),'ienes')

