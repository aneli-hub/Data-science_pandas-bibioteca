from importlib.metadata import distribution
from matplotlib import pyplot as plt
import pandas as pd


# ler o arquivo cvs
df_csv = pd.read_csv("dados_pandas.csv")


# quantidade, preco
df_filtrado = df_csv[df_csv["quantidade"] > 5]
print(df_filtrado)

df_ordenado = df_csv.sort_values(by="quantidade", ascending=False)
print(df_ordenado) # Do maior para o menor (Decrescente)

# Exibir estatisticas 
print(df_csv.describe())

# Criar coluna faturamento 
df_csv["faturamento"] = df_csv["quantidade"] * df_csv["preço"]

print(df_csv)


# Vendas
# camiseta, 70
# camiseta, 30
# calculando a media de preço do produto

media_produto = df_csv.groupby("Nome") ["preço"].mean()
print(media_produto)

# Grafico boxplot
# grid -> linhas  
df_csv.boxplot(column="preço", by="Nome", grid=True)

plt.title("distribuição de preço por produto")
plt.xlabel("preço")
plt.ylabel("Nome")

plt.show()

