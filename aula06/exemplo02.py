from sqlalchemy import create_engine
import pandas as pd

host = 'localhost' # Pode ser o IP
user = 'root'
password = ''
database = 'atividades_pedidos_aula02'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}') # URL de conexão

query = '''
SELECT
    p.codigo_pedido,
    c.nome,
    c.cidade,
    p.data_pedido,
    p.valor
FROM tb_pedidos p
INNER JOIN clientes c
    ON p.cliente_codigo = c.codigo_cliente
'''

try:
    # Lendo informaçoes
    df_relacionados = pd.read_sql(query, engine)
    print(df_relacionados)

except Exception as e:
    print(f'Erro ao conectar ao banco: {e}')

    # Limpando informaçoes do banco
try:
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
    print(df_sp_curitiba)

except Exception as e:
    print(f'Erro ao padronizar as informações: {e}')

