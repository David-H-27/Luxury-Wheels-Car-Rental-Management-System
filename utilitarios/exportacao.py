from pathlib import Path
from datetime import datetime

import pandas as pd

from database.database import conectar


PASTA_EXPORTS = (
    Path(__file__).resolve().parent.parent
    / "exports"
)


def obter_dados_tabela(tabela):
    tabelas_permitidas = [
        "veiculos",
        "clientes",
        "reservas",
        "formas_pagamento"
    ]

    if tabela not in tabelas_permitidas:
        return None

    conexao = conectar()

    try:
        dados = pd.read_sql_query(
            f"SELECT * FROM {tabela}",
            conexao
        )

        return dados

    finally:
        conexao.close()


def exportar_dados(tabela, formato):
    dados = obter_dados_tabela(tabela)

    if dados is None:
        return None

    PASTA_EXPORTS.mkdir(
        exist_ok=True
    )

    data_hora = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    nome_ficheiro = (
        f"{tabela}_{data_hora}"
    )

    if formato == "csv":
        caminho = (
            PASTA_EXPORTS
            / f"{nome_ficheiro}.csv"
        )

        dados.to_csv(
            caminho,
            index=False,
            encoding="utf-8-sig"
        )

    elif formato == "excel":
        caminho = (
            PASTA_EXPORTS
            / f"{nome_ficheiro}.xlsx"
        )

        dados.to_excel(
            caminho,
            index=False
        )

    else:
        return None

    return caminho





