import pandas as pd
from pathlib import Path

df_geral_import = pd.read_csv("data/raw/general_import.csv", dtype=str)
df_geral_export = pd.read_csv("data/raw/general_export.csv", dtype=str)
df_municipio_import = pd.read_csv("data/raw/cities_import.csv", dtype=str)
df_municipio_export = pd.read_csv("data/raw/cities_export.csv", dtype=str)


def padronizar_colunas(df):
    df = df.rename(columns={
        'coNcm': 'codigo_ncm',
        'year':'ano', 
        'country':'pais', 
        'state':'estado', 
        'ncm':'descricao_ncm',
        'headingCode':'codigo_sh4', 
        'heading':'descricao_sh4',
        'subHeadingCode':'codigo_sh6', 
        'subHeading': 'descricao_sh6',
        'metricKG':'volume_kg', 
        'noMunMinsgUf':'municipio'
       
 })
    
    return df

df_geral_import = padronizar_colunas(df_geral_import)
df_geral_export = padronizar_colunas(df_geral_export)
df_municipio_import = padronizar_colunas(df_municipio_import)
df_municipio_export = padronizar_colunas(df_municipio_export)

# print(df_geral_import.columns)
# print(df_geral_export.columns)
# print(df_municipio_import.columns)
# print(df_municipio_export.columns)

def converter_tipos(df):
    df['ano'] = df['ano'].astype(int)
    
    df['volume_kg'] = pd.to_numeric(df['volume_kg'])

    return df

df_geral_import = converter_tipos(df_geral_import)
df_geral_export = converter_tipos(df_geral_export)
df_municipio_import = converter_tipos(df_municipio_import)
df_municipio_export = converter_tipos(df_municipio_export)

# df_geral_import.info()
# df_geral_export.info()
# df_municipio_import.info()
# df_municipio_export.info()

df_geral_concatenada = pd.concat([df_geral_export, df_geral_import], ignore_index=True)
df_municipio_concatenada = pd.concat([df_municipio_export, df_municipio_import], ignore_index=True)

# print(df_geral_concatenada.shape)
# print(df_municipio_concatenada.shape)

pasta =  Path("data/processed")
pasta.mkdir(parents=True, exist_ok=True)

df_municipio_concatenada.to_csv(
    pasta /"municipal.csv",
    index = False,
    encoding = "utf-8"
)

df_geral_concatenada.to_csv(
    pasta /"geral.csv",
    index = False,
    encoding = "utf-8"
)


