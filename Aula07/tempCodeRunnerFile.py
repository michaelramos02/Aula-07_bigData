vendas = []


for v in range(10):
    valor = float(input('Digite o valor: '))
    vendas.append(valor)


    if vendas > 1000:
        print('Muito bom')
    elif vendas >= 700:
        print('Ok')
    else:
        print('dá para melhorar')

