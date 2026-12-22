import requests
import pandas as pd
from pathlib import Path


def extrair_dados(base, fluxo, dimensoes):

    url = f"https://api-comexstat.mdic.gov.br/{base}"

    parametros = {
        "flow": fluxo,
        "monthDetail": False,
        "period": {
            "from": "2010-01",
            "to": "2021-12"
        },
        "filters": [
            {
                "filter": "heading",
                "values": [5201]
            }
        ],
        "details": dimensoes,
        "metrics": ["metricKG"]
    }

    resposta = requests.post(
        url,
        params={"language": "pt"},
        json=parametros,
        timeout=120
    )

    resposta.raise_for_status()

    dados = resposta.json()["data"]["list"]

    df = pd.DataFrame(dados)
    df["fluxo"] = fluxo

    return df


dimensoes_geral = [
    "country",
    "state",
    "ncm",
    "heading",
    "subHeading"
]

dimensoes_municipal = [
    "country",
    "state",
    "city",
    "heading"
]



df_geral = pd.concat([
    extrair_dados("general", "export", dimensoes_geral),
    extrair_dados("general", "import", dimensoes_geral)
], ignore_index=True)




df_municipal = pd.concat([
    extrair_dados("cities", "export", dimensoes_municipal),
    extrair_dados("cities", "import", dimensoes_municipal)
], ignore_index=True)


# Armazenamento 

Path("dados").mkdir(exist_ok=True)

df_geral.to_csv(
    "dados/geral_bruto.csv",
    index=False,
    encoding="utf-8-sig"
)

df_municipal.to_csv(
    "dados/municipal_bruto.csv",
    index=False,
    encoding="utf-8-sig"
)


# Inspeção dos resultados

print("\nBASE GERAL")
print("Total de registros:", len(df_geral))
print(df_geral["fluxo"].value_counts())

print("\nBASE MUNICIPAL")
print("Total de registros:", len(df_municipal))
print(df_municipal["fluxo"].value_counts())

print("\nPrimeiras linhas da base municipal:")
print(df_municipal.head().to_string())

print("\nInformações da base municipal:")
df_municipal.info()

print("\nArquivos salvos com sucesso!")