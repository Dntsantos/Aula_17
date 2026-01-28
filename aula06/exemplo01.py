# pip install sqlalchemy pymysql
# pip install python-dotenv
from sqlalchemy import create_engine
from dotenv import load_dotenv
import pandas as pd
import numpy as np 
import os

load_dotenv()

host = os.getenv('DB_HOST')  # 127.0.0.1
user =  os.getenv('DB_USER')
password = os.getenv('DB_PASSWORD')
database = os.getenv('DB_DATABASE')

# host = 'localhost'  # 127.0.0.1
# user = 'root'
# password = ''
# database = 'atividades_pedidos_aula02'

# url de conexão
engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

try:
    df_clientes = pd.read_sql('clientes', engine)
    # print(df_clientes.head())

    df_pedidos = pd.read_csv('./aula06/tb_pedidos.csv')
    # print(df_pedidos.head())

except Exception as e:
    print(f'Erro ao conectar ao banco: {e}')


# Padronizando as informações
try:
    df_relacionados = pd.merge(
        df_clientes, 
        df_pedidos, 
        left_on='codigo_cliente',  
        right_on='cliente_codigo'
    )

    # print(df_relacionados[['codigo_pedido', 'nome', 'cidade', 'data_pedido', 'valor']])

    # Delimitando as variáveis
    df_relacionados = df_relacionados[['codigo_pedido', 'nome', 'cidade', 'data_pedido', 'valor']]

    # Ordenando o dataframe por data
    df_relacionados_ordenados = df_relacionados.sort_values(by='data_pedido', ascending=False)
    print(df_relacionados_ordenados)

    # Filtro por coluna
    # df_curitiba = df_relacionados[df_relacionados['cidade'] == 'Curitiba']  # Dados semente de uma cidade

    # Fitrando por Curitiba ou Sao Paulo
    print('\nFiltrando por São Paulo e Curitiba')
    df_sp_curitiba = df_relacionados_ordenados[
        (df_relacionados_ordenados['cidade'] == 'Curitiba') |
        (df_relacionados_ordenados['cidade'] == 'Sao Paulo')
    ]

    # print(df_sp_curitiba.sort_values(by='valor', ascending=False))
    print(df_sp_curitiba)

except Exception as e:
    print(f'Erro ao padronizar as informações: {e}')


# Obtendo medidas de tendencia central

try:
    array_valor = df_relacionados_ordenados['valor']

    media = np.mean(array_valor)
    mediana = np.median(array_valor)
    distancia_media_mediana = (media - mediana) / mediana

    print('\nMedidas Centrais')
    print(f'Média: {media:.2f}')
    print(f'Mediana: {mediana:.2f}')
    print(f'Distancia Media Mediana: {distancia_media_mediana:.3f}')

except Exception as e:
    print(f'Erro ao calcular medidas de tendência: {e}')

# calculando quartis

try:

    q1 = np.quantile(array_valor, .25) 
    q2 = np.quantile(array_valor, .50) 
    q3 = np.quantile(array_valor, .75) 
    
    print('\nMedidas de Posição: ')
    print(f'Q1: {q1:.2f}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3:.2f}')

except Exception as e:
    print(f'Erro ao calcular medidas estatisticas: {e}')
