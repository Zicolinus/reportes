"""Carrega os dados importados para a camada de tratamento em Python."""

from __future__ import annotations

import os
from collections.abc import Sequence
from dataclasses import dataclass

import pandas as pd
import psycopg
from psycopg import sql


ANOS_PROCESSAMENTO = (2024, 2025, 2026)


@dataclass(frozen=True)
class DadosImportados:
    trabalhadores: pd.DataFrame
    historico: pd.DataFrame
    processamentos: pd.DataFrame


def _ligar_base_dados() -> psycopg.Connection:
    return psycopg.connect(
        host=os.environ.get("PGHOST", "localhost"),
        port=os.environ.get("PGPORT", "5432"),
        dbname=os.environ.get("PGDATABASE", "reportes"),
        user=os.environ.get("PGUSER", "postgres"),
        password=os.environ.get("PGPASSWORD"),
    )


def _carregar_tabela(
    connection: psycopg.Connection,
    tabela: str,
) -> pd.DataFrame:
    with connection.cursor() as cursor:
        cursor.execute(
            sql.SQL("SELECT * FROM {}").format(sql.Identifier(tabela))
        )
        registos = cursor.fetchall()
        colunas = [coluna.name for coluna in cursor.description or ()]
    return pd.DataFrame.from_records(registos, columns=colunas)


def carregar_dados(
    anos_processamento: Sequence[int] = ANOS_PROCESSAMENTO,
) -> DadosImportados:
    """Lê trabalhadores, histórico e movimentos dos anos escolhidos."""
    anos = tuple(anos_processamento)
    if not anos:
        raise ValueError("Indica pelo menos um ano de processamento.")
    if len(set(anos)) != len(anos):
        raise ValueError("Não repitas anos de processamento.")
    anos_invalidos = sorted(set(anos) - set(ANOS_PROCESSAMENTO))
    if anos_invalidos:
        raise ValueError(
            "Anos de processamento não disponíveis: "
            + ", ".join(map(str, anos_invalidos))
        )

    with _ligar_base_dados() as connection:
        trabalhadores = _carregar_tabela(connection, "trabalhadores")
        historico = _carregar_tabela(connection, "historico")
        processamentos = pd.concat(
            [
                _carregar_tabela(connection, f"processamento_{ano}")
                for ano in anos
            ],
            ignore_index=True,
        )

    return DadosImportados(
        trabalhadores=trabalhadores,
        historico=historico,
        processamentos=processamentos,
    )
