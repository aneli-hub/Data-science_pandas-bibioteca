import csv 

dados = [

    ["Nome", "preço", "quantidade"],
    ["camiseta" , '10.00', '8.0'],
    ["tenis", '20.00', '5'],
    ["chinelo", '60.00', '1'],
    ["moletom", '170,00', '0'],
    ["jaqueta", '20.00' "2"]
    
 ]

# Criar aquivo 

with open("dados_pandas.csv", "w", newline="",encoding="utf-8") as cvsarquivo:
    escritor = csv.writer(cvsarquivo)
    escritor.writerows(dados)

