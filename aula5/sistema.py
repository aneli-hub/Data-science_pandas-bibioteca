import csv
from statistics import quantiles
import time

ARQUIVO = "produtos.csv"

# Assim que executar ele verifica se o arquivo existe e cria 

try:
    # x -> modelo unico de criancao
    with open(ARQUIVO, "X", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["Nome", "Quantidade", "Preço"])
except:
    pass # Se ja existe o arquivo ele segue em frente

while True:
    nome = input("Digite o nome do produto: ")
    quantidade = int(input("digite a quantidade: "))
    preco = float(input("Digite o preco: "))
    
    # Escrever no arquivo CSv
    with open(ARQUIVO, "a", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([nome, quantidade,preco])
        
    print(f"Produto {nome} adicionado com sucerro!")
   
   # Perguntar se deseja continuar no sistema
                                             
    continuar = input("Deseja adicionar outro? (s/n): ")
    if continuar == "n":
     print("saindo do sistema...")
     break
 
    print("-" * 30) # ------------------------------
    time.sleep(1) # Ele vai demorar um segundo para rodar de novo
 