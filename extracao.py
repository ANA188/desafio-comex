import pandas as pd
import requests
from pathlib import Path


def extrair_dados(base, fluxo, dimensoes):

    url = f"https://api-comexstat.mdic.gov.br/{base}"

    parametros = {
        "flow": fluxo,
        "monthDetail": False,
        "period": {"from": "2010-01", "to": "2021-12"},
        "filters": [{"filter": "heading", "values": [5201]}],
        "details": dimensoes,
        "metrics": ["metricKG"],
    }

    resposta = requests.post(
        url, json=parametros, params={"language": "pt"}, timeout=120
    )
    resposta.raise_for_status()
    dados = resposta.json()
    registros = dados["data"]["list"]

    df = pd.DataFrame(registros)
    df["fluxo"] = fluxo

    pasta = Path("data/raw")
    pasta.mkdir(parents=True, exist_ok=True)

    arquivo = pasta / f"{base}_{fluxo}.csv"
    df.to_csv(arquivo, index=False, encoding="utf-8")

    return df


dimensoes_gerais = ["country", "state", "ncm", "heading", "subHeading"]

dimensoes_municipais = ["country", "state", "city", "heading"]

df_geral_import = extrair_dados("general", "import", dimensoes_gerais)

df_geral_export = extrair_dados("general", "export", dimensoes_gerais)

df_municipal_import = extrair_dados("cities", "import", dimensoes_municipais)

df_municipal_export = extrair_dados("cities", "export", dimensoes_municipais)

# print(df_geral_import.shape)
# print(df_geral_export.shape)
# print(df_municipal_import.shape)
# print(df_municipal_export.shape)