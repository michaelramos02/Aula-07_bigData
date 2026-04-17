vendas = []
META = 1000
META_MINIMA = 700

for v in range(10):
    valor = float(input('Digite o valor: '))
    vendas.append(valor)

for v in vendas:
    if v >= META :
        print(f'\nR${v:.2f} Bateu meta')
    elif v >= META_MINIMA :
        print(f'\nR${v:.2f} Meta quase alcançada')
    else:
        print(f'\nR${v:.2f} Abaixo do esperado')

print("\nPrograma encerrado")