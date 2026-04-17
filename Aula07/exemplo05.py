# título, autor, ano de publicação, gênero e número de páginas

livros = []

for i in range(3):
    print(f'\n--------Livro {i+1} --------')
    livro = {}
    livro['titulo'] = input('Informa o nome do livro: ')
    livro['autor'] = input('Informa o nome do autor: ')
    livro['ano'] = int(input('Informa o nome do ano de publicação: '))
    livro['genero'] = input('Informa o genero do livro: ')
    livro['paginas'] = int(input('Informa o número de páginas do livro: '))
    livros.append(livro)
    print('Livro Cadastrado com sucesso!!!!')

print('\n LIVROS A PARTIR DE 2020')
for l in livros:
    if  l['ano'] >= 2020:
        print(l['titulo'],l['ano'])

