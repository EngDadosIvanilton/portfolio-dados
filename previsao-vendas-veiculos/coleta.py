"""Coleta a tabela de emplacamentos do site Autoo e salva em CSV.

Uso: python coleta.py
Precisa de internet. Se o site mudar de formato, a coleta para com erro
e o arquivo existente em dados/ não é alterado.
"""
from io import StringIO
from pathlib import Path

import pandas as pd
import requests

URL = "https://www.autoo.com.br/emplacamentos/"
DESTINO = Path(__file__).parent / "dados" / "emplacamentos.csv"
COLUNAS = {"Ano", "Jan", "Dez", "Total"}


def coletar() -> pd.DataFrame:
    resposta = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    resposta.raise_for_status()
    tabela = pd.read_html(StringIO(resposta.text), converters={"Total": str})[0]
    if not COLUNAS.issubset(tabela.columns):
        raise ValueError(f"Formato inesperado da tabela: {list(tabela.columns)}")
    return tabela


if __name__ == "__main__":
    coletar().to_csv(DESTINO, encoding="utf-8")
    print(f"Dados salvos em {DESTINO}")
