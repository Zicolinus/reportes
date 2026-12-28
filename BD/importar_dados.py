from __future__ import annotations

import argparse
import getpass
import os
import sys
from datetime import date, datetime
from pathlib import Path
from typing import TypeAlias

import psycopg
from openpyxl import load_workbook


# Resolve the project paths from this file, not from the shell's current folder.
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "raw_tables" / "trabalhadores_20261006.xlsx"
# Excel headers required by the workers import.
SOURCE_COLUMNS = (
    "Funcionário",
    "Nome Abreviado",
    "DataAdmissao",
    "DataDemissao",
    "CodDepartamento",
    "DataNascimento",
    "Nível Remuneratório",
    "Habilitação",
    "TipoContrato",
    "Sexo",
)

# Shape of one validated row sent to PostgreSQL.& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -h localhost -p 5432 -U postgres -d postgres -W -f ".\reportes\BD\criar_reportes.sql"
WorkerRecord: TypeAlias = tuple[
    str,
    str,
    date,
    date | None,
    str | None,
    date | None,
    str | None,
    str | None,
    str | None,
    str | None,
]

# Use bound parameters and update matching employees without deleting other rows.
UPSERT_SQL = """
INSERT INTO trabalhadores (
    funcionario, nome_abreviado, data_admissao, data_demissao,
    cod_departamento, data_nascimento, nivel_remuneratorio,
    habilitacao, tipo_contrato, sexo
) VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
)
ON CONFLICT (funcionario) DO UPDATE SET
    nome_abreviado = EXCLUDED.nome_abreviado,
    data_admissao = EXCLUDED.data_admissao,
    data_demissao = EXCLUDED.data_demissao,
    cod_departamento = EXCLUDED.cod_departamento,
    data_nascimento = EXCLUDED.data_nascimento,
    nivel_remuneratorio = EXCLUDED.nivel_remuneratorio,
    habilitacao = EXCLUDED.habilitacao,
    tipo_contrato = EXCLUDED.tipo_contrato,
    sexo = EXCLUDED.sexo
"""


def _text_value(
    value: object,
    column: str,
    row_number: int,
    *,
    required: bool = False,
) -> str | None:
    # Keep codes as text and reject missing values for required fields.
    if value is None:
        if required:
            raise ValueError(f"Linha {row_number}: falta o valor obrigatório {column}.")
        return None

    text = str(value).strip()
    if not text:
        if required:
            raise ValueError(f"Linha {row_number}: falta o valor obrigatório {column}.")
        return None
    return text


def _date_value(
    value: object,
    column: str,
    row_number: int,
    *,
    required: bool = False,
) -> date | None:
    # Convert Excel dates to Python dates and report malformed cells by row.
    if value is None or value == "":
        if required:
            raise ValueError(f"Linha {row_number}: falta a data obrigatória {column}.")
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
                f"Linha {row_number}: data inválida em {column}: {value!r}."
            ) from exc
    raise ValueError(
        f"Linha {row_number}: tipo de data inesperado em {column}: "
        f"{type(value).__name__}."
    )


def read_workers(source: Path) -> list[WorkerRecord]:
    # Read and validate the whole workbook before connecting to the database.
    if not source.is_file():
        raise FileNotFoundError(f"Ficheiro Excel não encontrado: {source}")

    workbook = load_workbook(source, read_only=True, data_only=True)
    try:
        worksheet = workbook.active
        rows = worksheet.iter_rows(values_only=True)
        headers = next(rows, None)
        if headers is None:
            raise ValueError(f"A folha de cálculo está vazia: {source}")

        missing_columns = [column for column in SOURCE_COLUMNS if column not in headers]
        if missing_columns:
            raise ValueError(
                "Faltam colunas obrigatórias no Excel: "
                + ", ".join(missing_columns)
            )
        positions = {column: headers.index(column) for column in SOURCE_COLUMNS}

        records: list[WorkerRecord] = []
        employee_ids: set[str] = set()
        for row_number, row in enumerate(rows, start=2):
            if not any(value is not None for value in row):
                continue

            employee_id = _text_value(
                row[positions["Funcionário"]],
                "Funcionário",
                row_number,
                required=True,
            )
            if employee_id in employee_ids:
                raise ValueError(
                    f"Linha {row_number}: número mecanográfico repetido "
                    f"({employee_id})."
                )
            employee_ids.add(employee_id)

            name = _text_value(
                row[positions["Nome Abreviado"]],
                "Nome Abreviado",
                row_number,
                required=True,
            )
            admission_date = _date_value(
                row[positions["DataAdmissao"]],
                "DataAdmissao",
                row_number,
                required=True,
            )
            records.append(
                (
                    employee_id,
                    name,
                    admission_date,
                    _date_value(
                        row[positions["DataDemissao"]],
                        "DataDemissao",
                        row_number,
                    ),
                    _text_value(
                        row[positions["CodDepartamento"]],
                        "CodDepartamento",
                        row_number,
                    ),
                    _date_value(
                        row[positions["DataNascimento"]],
                        "DataNascimento",
                        row_number,
                    ),
                    _text_value(
                        row[positions["Nível Remuneratório"]],
                        "Nível Remuneratório",
                        row_number,
                    ),
                    _text_value(
                        row[positions["Habilitação"]],
                        "Habilitação",
                        row_number,
                    ),
                    _text_value(
                        row[positions["TipoContrato"]],
                        "TipoContrato",
                        row_number,
                    ),
                    _text_value(row[positions["Sexo"]], "Sexo", row_number),
                )
            )

        if not records:
            raise ValueError(f"Não foram encontrados trabalhadores em {source}.")
        return records
    finally:
        workbook.close()


def _connection_parameters() -> dict[str, str]:
    # Read connection settings from the environment and prompt privately for a missing password.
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


def main(argv: list[str] | None = None) -> int:
    # Validate the workbook or import it, depending on the selected mode.
    parser = argparse.ArgumentParser(
        description="Importa trabalhadores de um ficheiro Excel para PostgreSQL."
    )
    parser.add_argument(
        "ficheiro",
        nargs="?",
        type=Path,
        default=DEFAULT_SOURCE,
        help="Excel de origem (por omissão, raw_tables/trabalhadores_20261006.xlsx).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Valida e conta as linhas sem ligar à base de dados.",
    )
    arguments = parser.parse_args(argv)

    records = read_workers(arguments.ficheiro)
    if arguments.dry_run:
        print(f"Validação concluída: {len(records)} trabalhadores em {arguments.ficheiro}.")
        return 0

    with psycopg.connect(**_connection_parameters()) as connection:
        with connection.cursor() as cursor:
            cursor.executemany(UPSERT_SQL, records)

    print(f"Importados/atualizados {len(records)} trabalhadores em reportes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
