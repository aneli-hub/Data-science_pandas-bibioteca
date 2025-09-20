import pandas as pd
import matplotlib.pyplot as pit

import streamlit as st
# pip install streamlit

st.title("visualização dos Dados")

# Upload do Arquivo CSV
arquivo = st.file_uploader("Envie seu arquivo CSV", type=["csv"])

# Verificar se o arquivo existe 
if arquivo is not None:
    # Ler arquivo
    df = pd.read_csv(arquivo)
    
    st.write("Dados carregados:")
    st.dataframe(df)
    
    #Selectbox - para tipo de grafico
    opcao = st.selectbox (
    "Escolha o tipo de gráfico: ",
    ["Barras", "Pizza", "Linha"]
        
    )

    # Grafico de barras 
    if opcao == "Barras":
       st.bar_chart(df.set_index("Nome")["quantidade"])

    # Grafico de pizza

    elif opcao == "Pizza":
       st.pyplot(df.set_index("Nome").plot.pie(y="quantidade").figure)
       
    # grafico em linha
    elif opcao == "Linha":
       st.line_chart(df.set_index("Nome")["quantidade"])
    
else:
       st.info("Envie um arquivo CSV com as colunas Nome e quantidade...")
    
# python -m streamlit run graficos_steam.py