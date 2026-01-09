import pandas as pd

produtos = ('Notebook', 'Smartphone', 'Tablet', 'Smartwatch', 'Camera', 'Notebook')
qtds_estoque = [16, 28, 19, 13, 26, 9]

serie_produtos = pd.Series(produtos)
serie_quantidade = pd.Series (qtds_estoque)
print(serie_quantidade)
#print(produtos)

#print(produtos)

#------------------------------------------------Printando pelo rótulo
#print(serie_produtos[1])
#------------------------------------------------Printando por 2 rótulos
#print(serie_produtos[[2, 3]].values)

#Filtrando os elementos
#print(serie_quantidade[serie_quantidade < 20]) #mostra os menores que 20
#print(serie_produtos[serie_produtos == 'Notebook' ])   #mostra somente os notebooks
#print(serie_produtos[serie_produtos.str.startswith('Smart') ])   #filtrando pelo inicio "Smart" 
#print(serie_produtos[serie_produtos.str.endswith('phone') ])   #filtrando pelo final "phone" 
#print(serie_produtos[serie_produtos.str.contains('phone') ])   #filtra se contiver a palavra em questão


#Operações:
serie_quantidade = serie_quantidade + 10
print(serie_quantidade)
serie_quantidade[serie_quantidade > 30] += 25
print(serie_quantidade)

#Multiplicação
preco = [3000, 800, 2500, 600, 1990, 850]
total = serie_quantidade * preco
print(total)