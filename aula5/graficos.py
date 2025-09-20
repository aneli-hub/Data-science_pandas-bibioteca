from encodings.cp437 import encoding_map
from math import pi
import pandas as pd
import matplotlib.pyplot as pit

ARQUIVO = "produtos.csv"
CAMPOS = ["Nome", "quantidade","preço"]

df = pd.read_csv(ARQUIVO, encoding="utf-8")

df["Faturamento"] = df["quantidade"] * df["preço"]
print(df)

df.boxplot(column="preço", by="Nome", grid=True)
pit.title("Distribuição de preço por nome")
pit.xlabel("preço")
pit.ylabel("Nome")

pit.show()



df.plot(kind="pie", x="Nome", y="preço", grid=True)
pit.title("Preço dos produtos")
pit.xlabel("Nome")
pit.ylabel("preço")

pit.show()

#cria graficos 
df.plot(kind="area", x="quantidade", y="preço", grid=True)
pit.title("quantidade dos produtos")
pit.xlabel("Nome")
pit.xlabel("quantidade")
pit.show()