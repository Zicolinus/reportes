-- Cria a base de dados reportes e o esquema inicial de trabalhadores (PostgreSQL).
-- Executar com o psql ligado a uma base de dados administrativa, por exemplo:
-- psql -d postgres -f "BD/criar_reportes.sql"
-- Este ficheiro usa comandos do psql (\gexec e \connect), não apenas SQL.

-- Interrompe a execução se algum comando falhar, evitando uma carga incompleta.
\set ON_ERROR_STOP on

-- Cria reportes apenas se ainda não existir; \gexec executa o SQL devolvido pela consulta.
SELECT 'CREATE DATABASE reportes'
WHERE NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'reportes')
\gexec

-- Liga o psql a base reportes; o importador enviara os dados para aqui.
\connect reportes

-- Define UTF-8 para preservar corretamente nomes acentuados.
SET client_encoding TO 'UTF8';

-- Cria a tabela trabalhadores, se necessário. Identificadores e códigos são texto; as datas usam DATE.
-- A chave primária em texto preserva zeros iniciais, como em 001.
BEGIN;
CREATE TABLE IF NOT EXISTS trabalhadores (
    funcionario VARCHAR(10) NOT NULL PRIMARY KEY,
    nome_abreviado VARCHAR(100) NOT NULL,
    data_admissao DATE NOT NULL,
    data_demissao DATE NULL,
    cod_departamento VARCHAR(20) NULL,
    data_nascimento DATE NULL,
    nivel_remuneratorio VARCHAR(20) NULL,
    habilitacao VARCHAR(20) NULL,
    tipo_contrato VARCHAR(20) NULL,
    sexo VARCHAR(10) NULL
);

-- Guarda descrições da tabela e das colunas nos metadados do PostgreSQL.
COMMENT ON TABLE trabalhadores IS 'Registos de trabalhadores importados da tabela de origem do CEGID Primavera.';
COMMENT ON COLUMN trabalhadores.funcionario IS 'Número mecanográfico; texto que preserva zeros iniciais.';
COMMENT ON COLUMN trabalhadores.nome_abreviado IS 'Nome abreviado do trabalhador para apresentação.';
COMMENT ON COLUMN trabalhadores.data_admissao IS 'Data de admissão do trabalhador.';
COMMENT ON COLUMN trabalhadores.data_demissao IS 'Data de demissão; NULL quando não existe data.';
COMMENT ON COLUMN trabalhadores.cod_departamento IS 'Código da última Unidade Orgânica do trabalhador.';
COMMENT ON COLUMN trabalhadores.data_nascimento IS 'Data de nascimento do trabalhador.';
COMMENT ON COLUMN trabalhadores.nivel_remuneratorio IS 'Código do último nível remuneratório.';
COMMENT ON COLUMN trabalhadores.habilitacao IS 'Código do nível de habilitação mais alto.';
COMMENT ON COLUMN trabalhadores.tipo_contrato IS 'Código do tipo de vínculo contratual.';
COMMENT ON COLUMN trabalhadores.sexo IS 'Código de sexo tal como recebido da origem.';

-- Os dados são importados diretamente do Excel pelo script BD/importar_dados.py.

-- Confirma a transacao de criacao da tabela e dos comentarios.
COMMIT;
