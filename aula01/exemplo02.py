import pandas as pd

produtos = ('Notebook', 'Smartphone', 'Tablet', 'Smartwatch', 'Camera' , 'Notebook')
qtds_estoque = [16, 28, 19, 13, 26, 9]

serie_estoque = pd.Series (qtds_estoque, index=produtos)
#print(serie_estoque)
#print(serie_estoque['Notebook'])
#print(serie_estoque[['Notebook', 'Tablet']].values)

#Filtrar
#print(serie_estoque[serie_estoque < 20])
#print(serie_estoque[serie_estoque.index.str.contains
print(serie_estoque[serie_estoque.index.str.startswith('Smart')])

serie_estoque += 5
print(serie_estoque)

#Acrescentar um novo produto *serie_estoque.loc[Headphone} = None]
serie_estoque['Headphone'] = None
print(serie_estoque)

#Cria a série preco
preco = pd.Series([3500, 2500, 1200, 1000, 1500, 2600], index=produtos)

#Multiplicação das série
serie_total_produtos = preco * serie_estoque
print(serie_total_produtos)