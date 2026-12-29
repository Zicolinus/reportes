
Criação de dashboards para monitorização de vários aspetos da gestão de pessoas na Lsiboa SRU.

Produção de relatórios da informação tratada e relacionada com as visualizações dos dashboards.


# Intruções gerais

## Pantones

As cores principais são:
    - #ab7854 — castanho
    - #f17aa9 — rosa
    - #bdfe00 — verde-lima
    - #6fcbdc — azul-ciano

As cores secundárias devem ser 40% mais claras que as cores principais e 40% mais escuras.
O preto e o branco também podem ser considerados para a produção dos elementos.

Para o dashboard, “40% mais claro” significa misturar 60% da cor principal com 40% de branco; “40% mais escuro” significa misturar 60% da cor principal com 40% de preto. Os tons derivados usados na interface são:

| Cor principal | 40% mais clara | 40% mais escura |
| --- | --- | --- |
| `#ab7854` | `#cdae98` | `#674832` |
| `#f17aa9` | `#f7afcb` | `#914965` |
| `#bdfe00` | `#d7fe66` | `#719800` |
| `#6fcbdc` | `#a9e0ea` | `#437a84` |

No dashboard, os tons escuros são usados para texto e superfícies com texto claro; as cores principais identificam os elementos de destaque; e os tons claros são usados em fundos de apoio. Branco é usado nos cartões. O CSS Module centraliza os valores em variáveis para que a paleta possa ser ajustada num só lugar.


## Programação de webapps ou websites

Os websites produzidos devem respeitar as seguintes regras:

### Dimensões

As dimensões de todos os elementos na página são definidos em medidas relativas preferencialmente à janela do browser em que está aberto o website (vw e vh, unidades viewport em relação à largura, width, e à altura, height).


### Usabilidade

O website deve ser otimizado para versão desktop e para versão mobile.
As instruções sobre o design do website em cada uma das versões, quando definidas especificamente, são identificadas da seguinte forma:

    - versão desktop: dskt{{__conteúdo__}}
    - versão mobile: mobl{{__conteúdo__}}

É possível que exista conteúdo para definição das versões relativamente extenso. Pode ser que o '__conteúdo__' esteja dividido por várias linhas.


### Idiomas

O website terá todo o texto, por defeito, em português.
Quando existir uma versão do texto em inglês, ou noutro idioma, será devidamente identificada da seguinte forma:

    - inglês: EN{__texto__}
    - francês: FR{__texto__}
    - espanhol: ES{__texto__}

A seleção do idioma será possibilitada por um botão na linha superior do website, cujo design está explicitado mais à frente.


### Navegação

A navegação deve usar endereços claros e estáveis:

- Utilizar um caminho no endereço para identificar uma página ou área própria do website, por exemplo, `dominio/area-1/sub-area-2`. Este endereço permite abrir e partilhar diretamente essa página ou área.
- Utilizar `#` seguido do identificador de uma secção para levar o utilizador a um ponto específico dentro de uma página, por exemplo, `dominio/area-1#contactos`. Esta parte do endereço chama-se fragmento ou âncora; não cria uma página separada, apenas indica a secção a apresentar.

A escolha entre um caminho e um fragmento deve depender da função da informação e da forma como se pretende navegar até ela, não da quantidade de texto ou de código.


### Formas de conteúdo a apresentar

O website terá conteúdo de vários tipos: texto, fotografias, vídeos, e documentos, para além dos elemntos interativos de visualização de dados gerados no backend, a partir do ficheiro tratamento_dados.py.

Deve ser possível fazer o download de documentos pdf.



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

## Infraestrutura do dashboard

### Arquitetura recomendada

- **Base de dados:** manter o PostgreSQL `reportes` numa rede privada, sem acesso direto a partir dos browsers dos utilizadores.
- **Backend e tratamento:** Python com FastAPI. A API autentica os pedidos, chama as funções de tratamento e devolve apenas os dados necessários ao ecrã. O módulo `tratamento_dados.py` fica independente da API para que as regras de tratamento possam ser desenvolvidas e revistas separadamente.
- **Frontend:** TypeScript com Next.js/React, aproveitando a aplicação existente em `website/`. O browser comunica apenas com a API; a lógica de negócio e as credenciais da base de dados permanecem no servidor.
- **Alojamento:** serviço ou máquina virtual Linux na intranet, com frontend e API em containers Docker; PostgreSQL em serviço separado. Um proxy inverso (por exemplo, Nginx) publica a aplicação por HTTPS e encaminha os pedidos para o frontend/API. O `docker-compose.yml` atual da pasta `website` usa `next dev` e deve ser tratado como configuração de desenvolvimento, não de produção.
- **Acesso e proteção:** integrar autenticação corporativa (Microsoft Entra ID/AD via OIDC, conforme a infraestrutura existente), aplicar permissões por perfil, limitar a rede e usar uma conta PostgreSQL de leitura para a aplicação. Manter credenciais em secrets/configuração do servidor, nunca no frontend ou no repositório. Como são dados de recursos humanos, aplicar os controlos internos de privacidade, retenção e auditoria.

Esta separação permite servir o dashboard em qualquer browser moderno da intranet, mantendo o tratamento em Python e a interface flexível em TypeScript. Não é necessário expor a base de dados à rede dos utilizadores.

### Estrutura de programação proposta

```text
reportes/
├── BD/
│   ├── criar_reportes.sql
│   ├── importar_dados.py
│   └── requirements.txt
├── tratamento_dados.py       # leitura da BD e funções de tratamento Python
└── raw_tables/
website/
├── app/
│   ├── dashboard/
│   │   ├── dashboard.module.css
│   │   └── page.tsx           # página inicial do dashboard
│   ├── page.tsx              # encaminha para /dashboard
│   ├── layout.tsx            # layout comum e metadados
│   └── globals.css
├── package.json
└── Dockerfile                # atualmente configurado para desenvolvimento
```

O ficheiro `BD/importar_dados.py` carrega os ficheiros de origem para PostgreSQL. `tratamento_dados.py` lê essas tabelas, sem voltar a ler os Excel; as regras de cálculo e agregação podem ser acrescentadas aí. A futura API FastAPI deve importar as funções desse módulo e fornecer os resultados ao frontend, sem duplicar regras de negócio.

Instalação dos pacotes de importação e tratamento, a partir de `reportes`:

```powershell
python -m pip install -r BD/requirements.txt
```

O módulo disponibiliza `carregar_dados()`, que devolve DataFrames de trabalhadores, histórico e processamentos. Usa as mesmas variáveis PostgreSQL do importador (`PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER` e `PGPASSWORD`).

### Website do dashboard: começar a trabalhar

O frontend está em `website/` e usa **Next.js 15**, **React 19** e **TypeScript**. Next.js trata das páginas e da navegação; React constrói os elementos da interface; TypeScript acrescenta verificação de tipos ao JavaScript. Não é necessário escrever JavaScript diretamente para começar nesta estrutura.

Pré-requisitos: Node.js 22 (ou versão LTS compatível) e npm. No PowerShell:

```powershell
Set-Location "website"
npm ci
npm run dev
```

Abrir `http://localhost:3000/dashboard` no browser. A página inicial `/` encaminha para `/dashboard`. Para validar uma versão de produção:

```powershell
npm run build
npm run start
```

#### O que significa `.tsx`?

`.tsx` é um ficheiro TypeScript que também pode conter **JSX**. JSX é a sintaxe que permite descrever elementos da página com etiquetas semelhantes a HTML, por exemplo `<section>` ou `<h1>`, dentro de funções TypeScript. O React transforma essa descrição numa interface.

Conceitos que aparecem em `page.tsx`:

- **Componente:** uma função, como `DashboardPage`, que devolve JSX. Nomes de componentes começam por maiúscula.
- **Expressões entre chavetas:** `{...}` insere um valor ou resultado JavaScript no JSX. Por exemplo, `{sections.map(...)}` percorre a lista e cria uma ligação por secção.
- **Props:** dados enviados a um componente. `EmptyPanel({ children }: { children: string })` recebe o texto entre a etiqueta de abertura e a de fecho; `string` indica ao TypeScript que esse texto é uma cadeia.
- **`className`:** nome da propriedade React para atribuir classes CSS. Usa-se em vez de `class`, que é uma palavra reservada do JavaScript.
- **`styles.nomeDaClasse`:** referência a uma classe do CSS Module importado. O Next.js gera nomes isolados para que esses estilos não afetem páginas alheias.
- **`key`:** identificador estável exigido pelo React nos elementos criados por `map`; aqui é o endereço interno ou o nome do indicador.
- **`export default`:** identifica o componente principal que o Next.js apresenta para a rota.

Esta página não tem `"use client"`: é um **Server Component** e o servidor gera o HTML inicial. Quando for necessário reagir a cliques, gerir filtros no browser ou usar estado local, essa funcionalidade deve ser isolada num componente client com a diretiva `"use client"` no início do respetivo ficheiro.

#### Ficheiros do frontend e respetivas funções

- `website/app/page.tsx`: rota `/`. Importa `redirect` do Next.js e encaminha a página inicial para `/dashboard`; assim, existe um endereço curto para abrir o painel.
- `website/app/dashboard/page.tsx`: rota `/dashboard` e conteúdo principal.
  - O objeto `metadata` define o título e a descrição próprios desta página.
  - As listas `sections` e `indicators` guardam o texto e os identificadores repetidos; mais tarde os indicadores calculados poderão ser fornecidos por uma API, sem mudar a estrutura do menu.
  - `EmptyPanel` é um componente pequeno reutilizado nos espaços reservados a gráficos. Recebe o texto através da prop `children`.
  - `DashboardPage` organiza a barra lateral, o aviso de protótipo, os cartões e as secções semânticas. Os links `#resumo`, `#estrutura`, `#evolucao` e `#formacao` saltam para os elementos que têm o mesmo `id`.
  - As chamadas `map` geram os links e os cartões a partir das listas. O valor `—` é intencional: indica que não existem dados ligados, não significa zero.
- `website/app/dashboard/dashboard.module.css`: apresentação exclusiva da rota do dashboard. No início estão as cores principais e os tons 40% mais claros/escuros; as restantes regras definem o menu, cartões, painéis vazios e aviso. Os blocos `@media` reorganizam o menu e as colunas para tablet e telemóvel.
- `website/app/layout.tsx`: layout raiz obrigatório do App Router. Define `lang="pt"`, os metadados comuns e envolve todas as páginas no elemento HTML. A propriedade `children` é a página da rota que o Next.js coloca dentro do layout.
- `website/app/globals.css`: regras base partilhadas, como o cálculo das dimensões e o estilo de reserva para páginas simples. O CSS Module do dashboard sobrepõe apenas o que a página precisa, evitando que os estilos específicos contaminem outras rotas.
- `website/package.json`: identifica o projeto, declara as dependências Next.js/React/TypeScript e define `npm run dev`, `npm run build` e `npm run start`.
- `website/next.config.ts`: configura opções do Next.js; atualmente ativa o modo estrito do React.
- `website/tsconfig.json`: opções do compilador TypeScript, incluindo verificação estrita de tipos e integração com o Next.js.
- `website/Dockerfile` e `website/docker-compose.yml`: configuração atual de desenvolvimento. O serviço web executa `next dev`; não é ainda uma configuração de produção.

No App Router do Next.js, uma pasta dentro de `app/` corresponde a um segmento do endereço, e o `page.tsx` dessa pasta fornece o conteúdo. Por exemplo, `app/dashboard/page.tsx` corresponde a `/dashboard`; `app/page.tsx` corresponde a `/`.

Esta versão é apenas a **estrutura visual**: valores e gráficos estão vazios, os filtros e definições de negócio ainda não foram acordados, e não há autenticação nem ligação à API. Não introduzir dados pessoais reais nem publicar esta página para utilizadores enquanto essas proteções não existirem.

### Próximas etapas antes de produção

1. Acordar os indicadores, regras de cálculo, filtros disponíveis e data de referência com os responsáveis pelos dados.
2. Implementar a API Python/FastAPI para aplicar essas regras e devolver apenas os resultados necessários. A API deve usar `tratamento_dados.py`; o browser não deve ligar diretamente ao PostgreSQL.
3. Decidir e configurar o fornecedor de autenticação corporativa (por exemplo, OIDC/Entra ID, se for o padrão da empresa), perfis de acesso e autorização na API. A identidade do fornecedor ainda não está definida no projeto.
4. Separar configuração de desenvolvimento e produção: compilar o Next.js para produção, executar frontend e API como serviços internos, guardar segredos fora do repositório, e publicar apenas através de proxy inverso com HTTPS.
5. Manter a base `reportes` e os seus backups sob gestão do serviço de dados. A base PostgreSQL configurada em `website/docker-compose.yml` é outro serviço de desenvolvimento e não deve ser confundida com `reportes`.


## Hosting local do dashboard para visualização de teste

Estes passos iniciam o frontend na própria máquina, para o abrir num browser. Não é necessário iniciar PostgreSQL nem o backend: nesta fase o dashboard é apenas visual e não carrega dados reais.

1. Abrir o projeto `verso` no VS Code.
2. Abrir um terminal PowerShell na pasta principal do projeto (a pasta que contém `website`).
3. Na primeira utilização, instalar as dependências e iniciar o servidor:

```powershell
Set-Location .\website
node --version
npm --version
npm ci
npm run dev
```

O projeto recomenda Node.js 22 ou uma versão LTS compatível. `npm ci` instala as dependências exatas registadas em `package-lock.json`; é necessário repeti-lo apenas quando se prepara a instalação pela primeira vez ou quando as dependências mudam. Nas utilizações seguintes, basta executar:

```powershell
Set-Location .\website
npm run dev
```

Manter o terminal aberto enquanto se utiliza o dashboard. Quando o Next.js indicar que o servidor está pronto, abrir `http://localhost:3000/dashboard` (ou `http://127.0.0.1:3000/dashboard`) no browser. O endereço `http://localhost:3000/` também encaminha para `/dashboard`.

Para terminar o servidor, voltar ao terminal e premir `Ctrl+C`. Se o Windows impedir a utilização da porta 3000 (por estar reservada ou ocupada), iniciar o Next.js numa porta alternativa e ligado apenas ao próprio computador:

```powershell
npm run dev -- --hostname 127.0.0.1 --port 3001
```

Nesse caso, abrir `http://localhost:3001/dashboard`. Este servidor de desenvolvimento é local e não deve ser usado para publicar o dashboard na intranet. A página continua sem autenticação e sem dados reais.


## Descrição do dashboard

Esta é a descrição gráfica do dashboard de visualização das caraterísticas da empresa, a sua composição, o seu histórico, a distribuição de trabaladores por Unidade Orgânica, Carreira, entre outros classificadores, exposição de indicadores, comparação de trabalhadores...

O dashboard está dividido em várias áreas:

    - Geral -> dados gerais da Lisboa SRU
    - Histórico -> dados históricos da empresa (e.g. número de trabalhadores e trabalhadoras, idades médias, )
    - Formação -> análise de tempo, custo e número de participações em formações
    - Vencimentos -> distribuição de vencimentos

A página de entrada no dashboard é a área geral.

### Geral

Fundo 



## Trabalhadores e trabalhadoras da Lisboa SRU




## Formação



## Horários de trabalho e absentismo



## Mobilidade

