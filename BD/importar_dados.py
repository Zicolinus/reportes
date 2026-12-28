from __future__ import annotations

import argparse
import getpass
import os
import sys
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Literal, TypeAlias

import psycopg
from openpyxl import load_workbook
from psycopg import sql


ROOT = Path(__file__).resolve().parents[1]
ValueKind: TypeAlias = Literal["text", "date", "integer", "numeric"]
Row: TypeAlias = tuple[object, ...]


@dataclass(frozen=True)
class Column:
    source: str
    target: str
    kind: ValueKind
    required: bool = False


@dataclass(frozen=True)
class ImportSpec:
    table: str
    source: Path
    columns: tuple[Column, ...]
    upsert_key: str | None = None
    reference_column: str | None = None


# Mapeia as colunas relevantes dos Excel para os nomes e tipos SQL.
WORKER_COLUMNS = (
    Column("Funcionário", "funcionario", "text", True),
    Column("Nome Abreviado", "nome_abreviado", "text", True),
    Column("DataAdmissao", "data_admissao", "date", True),
    Column("DataDemissao", "data_demissao", "date"),
    Column("CodDepartamento", "cod_departamento", "text"),
    Column("DataNascimento", "data_nascimento", "date"),
    Column("Nível Remuneratório", "nivel_remuneratorio", "text"),
    Column("Habilitação", "habilitacao", "text"),
    Column("TipoContrato", "tipo_contrato", "text"),
    Column("Sexo", "sexo", "text"),
)

HISTORY_COLUMNS = (
    Column("Funcionario", "funcionario", "text", True),
    Column("Nome", "nome", "text"),
    Column("DataInicio", "data_inicio", "date", True),
    Column("DataFim", "data_fim", "date"),
    Column("Carreira", "carreira", "text"),
    Column("DescCarreira", "desc_carreira", "text"),
    Column("Categoria", "categoria", "text"),
    Column("DescCategoria", "desc_categoria", "text"),
    Column("Nivel", "nivel", "text"),
    Column("DescrNivel", "descr_nivel", "text"),
    Column("ValorNivel", "valor_nivel", "numeric"),
)

PAYROLL_COLUMNS = (
    Column("Ano", "ano", "integer", True),
    Column("Mes", "mes", "integer", True),
    Column("Funcionario", "funcionario", "text", True),
    Column("Nome", "nome", "text"),
    Column("Departamento", "departamento", "text"),
    Column("TipoPessoalProc", "tipo_pessoal_proc", "text"),
    Column("TipoProc", "tipo_proc", "text"),
    Column("CodMov", "cod_mov", "text"),
    Column("Descricao", "descricao", "text"),
    Column("Valor", "valor", "numeric"),
    Column("ValorEncargos", "valor_encargos", "numeric"),
    Column("ValorMapaSS", "valor_mapa_ss", "numeric"),
    Column("ValorSujeitoIRS", "valor_sujeito_irs", "numeric"),
    Column("ValorDescontadoFaltas", "valor_descontado_faltas", "numeric"),
)


def _text_value(
    value: object,
    column: Column,
    row_number: int,
) -> str | None:
    if value is None:
        if column.required:
            raise ValueError(
                f"Linha {row_number}: falta o valor obrigatório {column.source}."
            )
        return None

    text = str(value).strip()
    if not text and column.required:
        raise ValueError(
            f"Linha {row_number}: falta o valor obrigatório {column.source}."
        )
    return text or None


def _date_value(
    value: object,
    column: Column,
    row_number: int,
) -> date | None:
    if value is None or value == "":
        if column.required:
            raise ValueError(
                f"Linha {row_number}: falta a data obrigatória {column.source}."
            )
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError as exc:
            raise ValueError(
                f"Linha {row_number}: data inválida em {column.source}: {value!r}."
            ) from exc
    raise ValueError(
        f"Linha {row_number}: tipo de data inesperado em {column.source}: "
        f"{type(value).__name__}."
    )


def _decimal_value(
    value: object,
    column: Column,
    row_number: int,
) -> Decimal | None:
    if value is None or value == "":
        if column.required:
            raise ValueError(
                f"Linha {row_number}: falta o valor obrigatório {column.source}."
            )
        return None
    try:
        amount = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(
            f"Linha {row_number}: valor numérico inválido em {column.source}: "
            f"{value!r}."
        ) from exc
    if not amount.is_finite():
        raise ValueError(
            f"Linha {row_number}: valor numérico não finito em {column.source}."
        )
    return amount


def _integer_value(
    value: object,
    column: Column,
    row_number: int,
) -> int | None:
    number = _decimal_value(value, column, row_number)
    if number is None:
        return None
    if number != number.to_integral_value():
        raise ValueError(
            f"Linha {row_number}: esperava um inteiro em {column.source}, "
            f"recebi {value!r}."
        )
    return int(number)


def _convert(value: object, column: Column, row_number: int) -> object:
    if column.kind == "text":
        return _text_value(value, column, row_number)
    if column.kind == "date":
        return _date_value(value, column, row_number)
    if column.kind == "integer":
        return _integer_value(value, column, row_number)
    return _decimal_value(value, column, row_number)


def read_table(spec: ImportSpec) -> list[Row]:
    # Lê apenas as colunas mapeadas e valida cada linha antes da ligação à BD.
    if not spec.source.is_file():
        raise FileNotFoundError(f"Ficheiro Excel não encontrado: {spec.source}")

    workbook = load_workbook(spec.source, read_only=True, data_only=True)
    try:
        rows = workbook.active.iter_rows(values_only=True)
        headers = next(rows, None)
        if headers is None:
            raise ValueError(f"A folha de cálculo está vazia: {spec.source}")

        missing = [column.source for column in spec.columns if column.source not in headers]
        if missing:
            raise ValueError(
                f"{spec.source.name}: faltam colunas: {', '.join(missing)}."
            )
        positions = [headers.index(column.source) for column in spec.columns]

        records: list[Row] = []
        employee_ids: set[str] = set()
        for row_number, row in enumerate(rows, start=2):
            source_values = [
                row[index] if index < len(row) else None
                for index in positions
            ]
            if not any(value is not None and value != "" for value in source_values):
                continue

            if spec.table.startswith("processamento_"):
                identity_indices = [
                    i for i, column in enumerate(spec.columns)
                    if column.target in {"ano", "mes", "funcionario"}
                ]
                if all(
                    source_values[index] is None or source_values[index] == ""
                    for index in identity_indices
                ):
                    print(
                        f"Aviso: {spec.source.name}, linha {row_number}: "
                        "ignorada por não ter Ano, Mes nem Funcionario.",
                        file=sys.stderr,
                    )
                    continue

            record = tuple(
                _convert(value, column, row_number)
                for value, column in zip(source_values, spec.columns)
            )
            if spec.table == "trabalhadores":
                employee_id = str(record[0])
                if employee_id in employee_ids:
                    raise ValueError(
                        f"{spec.source.name}, linha {row_number}: número "
                        f"mecanográfico repetido ({employee_id})."
                    )
                employee_ids.add(employee_id)
            records.append(record)

        if not records:
            raise ValueError(f"Não foram encontrados registos em {spec.source}.")
        return records
    finally:
        workbook.close()


def _validate_references(
    specs: tuple[ImportSpec, ...],
    records_by_table: dict[str, list[Row]],
) -> None:
    # Confirma que cada trabalhador referenciado existe na folha de trabalhadores.
    worker_spec = next(spec for spec in specs if spec.table == "trabalhadores")
    worker_ids = {str(record[0]) for record in records_by_table[worker_spec.table]}

    for spec in specs:
        if spec.reference_column is None:
            continue
        index = next(
            i for i, column in enumerate(spec.columns)
            if column.target == spec.reference_column
        )
        missing = {
            str(record[index])
            for record in records_by_table[spec.table]
            if str(record[index]) not in worker_ids
        }
        if missing:
            examples = ", ".join(sorted(missing)[:5])
            raise ValueError(
                f"{spec.table}: {len(missing)} números mecanográficos não "
                f"existem na origem trabalhadores ({examples})."
            )


def _insert_statement(spec: ImportSpec) -> sql.Composable:
    # Cria um INSERT parametrizado; só a tabela trabalhadores usa upsert.
    names = [column.target for column in spec.columns]
    statement = sql.SQL("INSERT INTO {} ({}) VALUES ({})").format(
        sql.Identifier(spec.table),
        sql.SQL(", ").join(sql.Identifier(name) for name in names),
        sql.SQL(", ").join(sql.Placeholder() for _ in names),
    )
    if spec.upsert_key is not None:
        updates = [
            sql.SQL("{} = EXCLUDED.{}").format(
                sql.Identifier(name),
                sql.Identifier(name),
            )
            for name in names
            if name != spec.upsert_key
        ]
        statement += sql.SQL(" ON CONFLICT ({}) DO UPDATE SET {}").format(
            sql.Identifier(spec.upsert_key),
            sql.SQL(", ").join(updates),
        )
    return statement


def _connection_parameters() -> dict[str, str]:
    # Usa a configuração local do PostgreSQL e pede a palavra-passe sem a mostrar.
    parameters = {
        "host": os.environ.get("PGHOST", "localhost"),
        "port": os.environ.get("PGPORT", "5432"),
        "dbname": os.environ.get("PGDATABASE", "reportes"),
        "user": os.environ.get("PGUSER", "postgres"),
    }
    if "PGPASSWORD" in os.environ:
        parameters["password"] = os.environ["PGPASSWORD"]
    elif sys.stdin.isatty():
        parameters["password"] = getpass.getpass("Palavra-passe PostgreSQL: ")
    else:
        raise RuntimeError(
            "Define PGPASSWORD ou executa este importador num terminal interativo."
        )
    return parameters


def _make_specs(arguments: argparse.Namespace) -> tuple[ImportSpec, ...]:
    # Define a origem e o destino de cada folha Excel.
    return (
        ImportSpec(
            "trabalhadores",
            arguments.trabalhadores,
            WORKER_COLUMNS,
            upsert_key="funcionario",
        ),
        ImportSpec(
            "historico",
            arguments.historico,
            HISTORY_COLUMNS,
            reference_column="funcionario",
        ),
        *(
            ImportSpec(
                f"processamento_{year}",
                getattr(arguments, f"processamento_{year}"),
                PAYROLL_COLUMNS,
                reference_column="funcionario",
            )
            for year in (2024, 2025, 2026)
        ),
    )


def main(argv: list[str] | None = None) -> int:
    # Valida todos os ficheiros; depois importa-os numa única transação.
    parser = argparse.ArgumentParser(
        description="Importa tabelas Excel para a base de dados PostgreSQL reportes."
    )
    parser.add_argument(
        "--trabalhadores",
        type=Path,
        default=ROOT / "raw_tables" / "trabalhadores_20261006.xlsx",
    )
    parser.add_argument(
        "--historico",
        type=Path,
        default=ROOT / "raw_tables" / "historico_20261104.xlsx",
    )
    for year in (2024, 2025, 2026):
        parser.add_argument(
            f"--processamento-{year}",
            type=Path,
            default=ROOT / "raw_tables" / f"processamento_{year}.xlsx",
        )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Valida os Excel e mostra a contagem sem alterar a base de dados.",
    )
    arguments = parser.parse_args(argv)

    specs = _make_specs(arguments)
    records_by_table = {
        spec.table: read_table(spec)
        for spec in specs
    }
    _validate_references(specs, records_by_table)

    if arguments.dry_run:
        for spec in specs:
            print(f"{spec.table}: {len(records_by_table[spec.table])} linhas validadas.")
        return 0

    # Substitui os instantâneos dependentes e atualiza os trabalhadores atomicamente.
    with psycopg.connect(**_connection_parameters()) as connection:
        with connection.cursor() as cursor:
            for spec in specs:
                if spec.upsert_key is None:
                    cursor.execute(
                        sql.SQL("DELETE FROM {}").format(sql.Identifier(spec.table))
                    )
                cursor.executemany(
                    _insert_statement(spec),
                    records_by_table[spec.table],
                )

    for spec in specs:
        print(f"{spec.table}: {len(records_by_table[spec.table])} linhas importadas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
