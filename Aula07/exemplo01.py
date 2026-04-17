lst_vazia_meses = []

lst_meses = ['Janeiro', 'Fevereiro','Março', 'Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro']

print(lst_meses[0]) #primeiro
print(lst_meses[2]) # indice 2 ( terceiro elemento )
print(lst_meses[-1]) # último 
print(lst_meses[-2]) # Pnultimo

#fatiamento 

print(lst_meses[:4]) # Do inicio ao inidice 4-1

print(lst_meses[4:]) # Imprime a partir do indice 2 ate o final.

print(lst_meses[2:4]) # Imprime a partir do 2 até a posição 4-1

print(lst_meses)


# FOR em listas 

for p in lst_meses:
    print(p)