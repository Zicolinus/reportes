
Criação de dashboards para monitorização de vários aspetos da gestão de pessoas na Lsiboa SRU.

Produção de relatórios da informação tratada e relacionada com as visualizações dos dashboards.


# Tabelas de origem dos dados

As tabelas extraídas do CEGID Primavera estão localizadas na pasta raw_tables, em formato de ficheiros excel.

## Tabela trabalhadores

Colunas:
    - Funcionário -> número mecanográfico dos trabalhadores; em formato texto, ###; manter como texto para preservar zeros iniciais (relevante)
    - Nome Abreviado -> forma curta dos nomes dos trabalhadores, mais apropriada para visualização de dados (relevante)
    - DataAdmissao -> data de admissão (relevante)
    - DataDemissao -> data de demissão (relevante)
    - CodDepartamento -> código da última Unidade Orgânica a que o trabalhador esteve afeto (relevante)
    - DataNascimento -> data de nascimento (relevante)
    - Nível Remuneratório -> código do último nível remuneratório do trabalhador (relevante)
    - Habilitação -> código do nível de habilitação mais alto do trabalhador (relevante)
    - TipoContrato -> código do tipo de vínculo contratual do trabalhador com a Lisboa SRU (relevante)
    - Sexo (relevante)


## Tabela historico

Colunas:
    - Funcionário -> número mecanográfico dos trabalhadores; em formato texto, ###; pode ser transformado em formato número inteiro (relevante)
    - Nome -> nome completo dos trabalhadores (relevante)
    - DataInicio -> data de início do período do trabalhador naquele nível remuneratório (relevante)
    - DataFim -> data de fim do período do trabalhador naquele nível remuneratório (relevante)
    - Carreira -> código da carreira do trabalhador (relevante)
    - DescCarreira -> carreira do trabalhador (relevante)
    - Categoria -> código da categoria do trabalhador (relevante)
    - DescCategoria -> categoria do trabalhador (relevante)
    - Nivel -> código do nível remuneratório (relevante)
    - DescrNivel -> descrição do nível remuneratório (relevante)
    - ValorNivel -> valor da remuneração correspondente ao nível (relevante)


## Tabela niveis_remuneratorios

Colunas:
    - Nível -> código do nível remuneratório (relevante)
    - Descrição -> primeira parte da descrição do nível remuneratório (relevante)
    - Transição -> não sei o que é
    - Nível Transição -> não sei o que é
    - Indice -> não sei o que é
    - Valor -> valor remuneratório correspondente ao nível e ao ano identificado na data na coluna 'Datainicial' (relevante)
    - DataInicial -> data em que o trabalhador passou a estar integrado naquele nível remuneratório (relevante)


## Tabela processamento_####

Várias tabelas com os processamentos salariais anuais.

Colunas:
    - Ano (relevante)
    - Mes (relevante)
    - Funcionario -> número mecanográfico dos trabalhadores; em formato texto, ###; pode ser transformado em formato número inteiro (relevante)
    - Nome -> nome completo dos trabalhadores (relevante)
    - OrgaoSocial -> não sei o que é
    - Contribuinte -> número de contribuinte do trabalhador
    - NumSSocial -> número de segurança social do trabalhador
    - NumCGA -> número da Caixa Geral de Aposentações do trabalhador
    - Departamento -> Unidade Orgânica (relevante)
    - TipoPessoalProc -> tipo de vínculo contratual (relevante)
    - TipoProc -> tipo de processamento (relevante)
    - CodMov -> código do movimento (relevante)
    - Descrição -> descrição do movimento (relevante)
    - Valor -> valor dos movimentos a receber ou devidos pelo trabalhador (é negativo se for um desconto do vencimento) (relevante)
    - ValorEncargos -> valor pago pela empresa como encargo sobre o trabalhador (relevante)
    - ValorMapaSS -> soma dos valores pagos à Segurança Social (corresponde à soma dos valores, para cada trabalhador em cada mês, em 'Valor' e 'ValorEncargos' dos movimentos com descrição 'Segurança Social') (relevante)
    - ValorSujeitoIRS -> valores, dos valores na coluna 'Valor', que estão sujeitos ao cálculo dos descontos de IRS (relevante)
    - ValorDescontadoFaltas -> valores descontados do subsídio devido a absentismo (relevante)
    - ContaCBL -> não sei o que é
    - CCusto -> não sei o que é
    - Organica -> não sei o que é
    - Fonte -> não sei o que é
    - Atividade -> não sei o que é
    - ProgMedida -> não sei o que é
    - Economica -> não sei o que é
    - Diario -> não sei o que é
    - NumDiario -> não sei o que é


## Tabela lista_formacoes

Colunas:
    - PlanoFormacao -> código do plano de formação (relevante)
    - Curso -> código da formação (relevante)
    - Descricao -> título da formação (relevante)
    - TipoAccao -> não sei o que é
    - Obrigatorio -> se é uma formação obrigatória ou não (relevante)
    - ProcedimentoContratacao -> código interno do procedimento de contratação
    - EstadoCurso -> não sei o que é
    - DisponivelOMNIA -> não sei o que é
    - TotalHoras -> número de horas da formação (relevante)
    - EntidadeFormadora -> entidade formadora (relevante)
    - DataLimiteInscricao -> data limite para os trabalhadores se inscreverem
    - Ocorrencia -> não sei o que é
    - DataInicio -> data de início da formação (relevante)
    - DataFim -> data de fim da formação (relevante)
    - NrInscritos -> número de pessoas inscritas na formação (relevante)
    - Custo -> custo total da formação (relevante)


## Tabela formacoes

Colunas:
    - CodDepartamento -> código da Unidade Orgânica do trabalhador (relevante)
    - DescDepartamento -> Unidade Orgânica do trabalhador
    - Codigo -> número mecanográfico dos trabalhadores; em formato texto, ###; pode ser transformado em formato número inteiro (relevante)
    - Nome -> nome completo dos trabalhadores (relevante)
    - DataSaida -> data de demissão
    - ProcedimentoContratacao -> código interno do procedimento de contratação
    - CodCurso -> código da formação (relevante)
    - DescCurso -> título da formação (relevante)
    - NIFEntidadeFormadora -> NIF da entidade formadora
    - EntidadeFormadora -> entidade formadora
    - DataInicio -> data de início da formação ou data em que o trabalhador começou a formação (relevante)
    - DataFim -> data de fim da formação ou data em que o trabalhador terminou a formação (relevante)
    - AnoConclusao -> ano de conclusão da formação
    - Horas -> número de horas de formação realizadas
    - Custo -> custo devido pela formação do trabalhador (custo individual; por erro, em alguns casos, este é o custo pago pela empresa para a formação no total, e não por trabalhador)
    - Estado -> irrelevante
    - Motivo -> irrelevante
    - PlanoFormacao -> terminados em 1 é __________, terminados em 2 é ____________


# Base de dados

A base de dados relacional programada em SQL está na pasta ./reportes/BD.

A primeira tabela a adicionar à base de dados é a tabela de trabalhadores: trabalhadores_AAAAMMDD.xlsx.

A segunda tabela a adicionar à base de dados é a tabela do histórico dos trabalhadores: historico_AAAAMMDD.xlsx. Esta tabela relaciona-se com a tabela dos trabalhadores através do número mecanográfico dos trabalhadores.

Depois, as tabelas do processamento salarial também são adicionadas à base de dados, ligadas à tabela dos trabalhadores através do número mecanográfico.

### Esquema atual

O esquema abaixo corresponde às tabelas implementadas em `BD/criar_reportes.sql`. As tabelas `historico` e `processamento_AAAA` usam uma chave técnica própria e uma chave estrangeira para `trabalhadores(funcionario)`. Os valores monetários usam `NUMERIC` sem escala fixa, para não impor arredondamento.

#### `trabalhadores` (versão 1)

Uma linha por trabalhador. `funcionario` é a chave primária e deve continuar a ser texto, para preservar zeros iniciais (por exemplo, `001`). Os códigos de departamento, nível remuneratório, habilitação, tipo de contrato e sexo também são texto, pois são códigos e não valores para cálculo. As datas são armazenadas como `DATE`.

| Coluna SQL | Coluna de origem no Excel | Tipo SQL | Nulo |
| --- | --- | --- | --- |
| `funcionario` | `Funcionário` | `VARCHAR(10)` | Não |
| `nome_abreviado` | `Nome Abreviado` | `VARCHAR(100)` | Não |
| `data_admissao` | `DataAdmissao` | `DATE` | Não |
| `data_demissao` | `DataDemissao` | `DATE` | Sim |
| `cod_departamento` | `CodDepartamento` | `VARCHAR(20)` | Sim |
| `data_nascimento` | `DataNascimento` | `DATE` | Sim |
| `nivel_remuneratorio` | `Nível Remuneratório` | `VARCHAR(20)` | Sim |
| `habilitacao` | `Habilitação` | `VARCHAR(20)` | Sim |
| `tipo_contrato` | `TipoContrato` | `VARCHAR(20)` | Sim |
| `sexo` | `Sexo` | `VARCHAR(10)` | Sim |

#### `historico` (versão 1)

Uma linha por período histórico. `funcionario` mantém-se texto para corresponder à chave de `trabalhadores` e preservar zeros iniciais. `id` é uma chave técnica; não se presume que os restantes campos sejam únicos.

| Coluna SQL | Coluna de origem no Excel | Tipo SQL | Nulo |
| --- | --- | --- | --- |
| `id` | — | `BIGINT IDENTITY PRIMARY KEY` | Não |
| `funcionario` | `Funcionario` | `VARCHAR(10) REFERENCES trabalhadores(funcionario)` | Não |
| `nome` | `Nome` | `TEXT` | Sim |
| `data_inicio` | `DataInicio` | `DATE` | Não |
| `data_fim` | `DataFim` | `DATE` | Sim |
| `carreira` | `Carreira` | `TEXT` | Sim |
| `desc_carreira` | `DescCarreira` | `TEXT` | Sim |
| `categoria` | `Categoria` | `TEXT` | Sim |
| `desc_categoria` | `DescCategoria` | `TEXT` | Sim |
| `nivel` | `Nivel` | `TEXT` | Sim |
| `descr_nivel` | `DescrNivel` | `TEXT` | Sim |
| `valor_nivel` | `ValorNivel` | `NUMERIC` | Sim |

#### `processamento_2024`, `processamento_2025` e `processamento_2026` (versão 1)

As três tabelas têm o mesmo esquema e guardam os movimentos salariais do respetivo ficheiro anual. Cada linha da origem é mantida: podem existir movimentos com os mesmos campos relevantes. `id` identifica cada linha sem deduplicar os movimentos.

| Coluna SQL | Coluna de origem no Excel | Tipo SQL | Nulo |
| --- | --- | --- | --- |
| `id` | — | `BIGINT IDENTITY PRIMARY KEY` | Não |
| `ano` | `Ano` | `SMALLINT` | Não |
| `mes` | `Mes` | `SMALLINT` (1–12) | Não |
| `funcionario` | `Funcionario` | `VARCHAR(10) REFERENCES trabalhadores(funcionario)` | Não |
| `nome` | `Nome` | `TEXT` | Sim |
| `departamento` | `Departamento` | `TEXT` | Sim |
| `tipo_pessoal_proc` | `TipoPessoalProc` | `TEXT` | Sim |
| `tipo_proc` | `TipoProc` | `TEXT` | Sim |
| `cod_mov` | `CodMov` | `TEXT` | Sim |
| `descricao` | `Descricao` | `TEXT` | Sim |
| `valor` | `Valor` | `NUMERIC` | Sim |
| `valor_encargos` | `ValorEncargos` | `NUMERIC` | Sim |
| `valor_mapa_ss` | `ValorMapaSS` | `NUMERIC` | Sim |
| `valor_sujeito_irs` | `ValorSujeitoIRS` | `NUMERIC` | Sim |
| `valor_descontado_faltas` | `ValorDescontadoFaltas` | `NUMERIC` | Sim |

Os campos `Contribuinte`, `NumSSocial` e `NumCGA`, bem como os campos contabilísticos não assinalados como relevantes, não são importados.

SQL para criar a tabela de trabalhadores (executar depois de selecionar a base de dados `reportes`; este comando isolado cria a estrutura, não importa os dados do Excel):

```sql
CREATE TABLE trabalhadores (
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
```

O ficheiro `BD/criar_reportes.sql` é um script PostgreSQL executado com `psql`. Cria a base de dados `reportes` se ainda não existir e cria as cinco tabelas documentadas acima, sem copiar os registos do Excel para o SQL. Executar a partir da pasta `reportes` com `psql -d postgres -f "BD/criar_reportes.sql"`. O script contém comandos específicos do `psql` (`\gexec` e `\connect`), pelo que não deve ser executado como SQL puro num editor que não os suporte.

Para importar diretamente do Excel, o script `BD/importar_dados.py` lê os cinco ficheiros de origem e envia os registos para PostgreSQL. Instalar as dependências uma vez com `python -m pip install -r BD/requirements.txt`; depois de criar a base e as tabelas, executar `python BD/importar_dados.py`. Por omissão, usa `raw_tables/trabalhadores_20261006.xlsx`, `raw_tables/historico_20261104.xlsx` e `raw_tables/processamento_2024.xlsx`, `processamento_2025.xlsx` e `processamento_2026.xlsx`. Cada caminho pode ser substituído pelas opções `--trabalhadores`, `--historico` ou `--processamento-AAAA`. A opção `--dry-run` valida e conta as linhas, incluindo as referências aos trabalhadores, sem ligar à base de dados.

A ligação usa as variáveis de ambiente PostgreSQL `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER` e `PGPASSWORD` (por omissão, `localhost:5432`, utilizador `postgres` e base `reportes`). Se `PGPASSWORD` não estiver definida, o importador pede a palavra-passe sem a mostrar no terminal. Não a guardar no código ou no repositório. A importação atualiza os trabalhadores existentes e acrescenta novos, mas não elimina registos que não constem no Excel.

Em cada execução, os dados das tabelas `historico` e `processamento_2024`–`processamento_2026` são substituídos pelos ficheiros indicados. Os trabalhadores são atualizados ou acrescentados, sem eliminar os que já existam. A carga é feita numa transação: se ocorrer um erro, as alterações dessa execução são revertidas.

Linhas dos processamentos sem `Ano`, `Mes` e `Funcionario` são ignoradas como linhas não associáveis a um movimento individual; o importador emite um aviso com o ficheiro e o número da linha.



# Dashboards e relatórios a produzir

## Data de referência

Devido à disponibilidade dos dados de processamento salarial, a data de referência a considerar deve ser 

## Trabalhadores e trabalhadoras da Lisboa SRU




## Formação



## Horários de trabalho e absentismo



## Mobilidade

