# FilaFácil

Aplicação de linha de comando para registrar e acompanhar coletas logísticas. O projeto substitui o armazenamento em JSON por um banco de dados relacional, acessado com o ORM SQLAlchemy, para tornar a persistência e as consultas mais estruturadas.

## Requisitos

- [Python 3.13](https://www.python.org/downloads/) ou superior;
- [uv](https://docs.astral.sh/uv/), para criar o ambiente e instalar as dependências;
- Git, para clonar o repositório.

A única dependência de execução da aplicação é `sqlalchemy>=2.1.9`.

## Como instalar e rodar

Clone o repositório e entre na raiz do projeto:

```bash
git clone <URL_DO_REPOSITORIO>
cd filafacil
```

Instale as dependências exatamente nas versões registradas em `uv.lock`:

```bash
uv sync --locked
```

Inicie a aplicação:

```bash
uv run filafacil
```

> Execute o último comando a partir da raiz do projeto. O caminho do banco de dados é relativo à pasta atual: ao rodar o comando em outra pasta, a aplicação criará ali outro banco vazio.

## Banco de dados

O projeto usa SQLite com SQLAlchemy. O arquivo do banco fica em `data/coletas.db`, relativo à raiz a partir da qual a aplicação é executada.

Não há configuração manual: antes de mostrar o menu, `main()` chama `make_tables()`. Essa função cria a pasta `data/`, quando necessário, e cria a tabela `coletas` automaticamente na primeira execução.

## Menu

Ao iniciar, a aplicação oferece as opções abaixo:

| Opção | Ação |
| --- | --- |
| `1` | Cadastra uma coleta com nome do cliente, endereço, quantidade de pacotes e prioridade. A prioridade padrão é `normal`. |
| `2` | Lista todas as coletas cadastradas, da mais antiga para a mais recente. |
| `3` | Filtra coletas por status, prioridade ou nome do cliente. |
| `4` | Atualiza o status de uma coleta informando seu ID. |
| `5` | Remove uma coleta pelo ID, mas só conclui a remoção depois da confirmação `s`. Com `n` ou outra resposta, a remoção é cancelada. |
| `0` | Encerra o programa. |

## Arquitetura

O código é organizado em três camadas:

- **Controller** (`controller.py`): apresenta o menu, lê as entradas do terminal e mostra as mensagens ao usuário.
- **Service** (`service.py`): aplica as validações e coordena as regras da aplicação, como cadastro, filtro, atualização e remoção.
- **Repository** (`repository.py`): concentra o acesso ao banco, executando as consultas e alterações por meio das sessões do SQLAlchemy.

Como apoio a essas camadas, `models.py` define a entidade `Coleta` e seus estados/prioridades, enquanto `database.py` configura o SQLite e a criação das tabelas.

## Decisões

A busca por nome usa o critério **contém**: uma pesquisa por parte do nome encontra todas as coletas cujo nome do cliente inclui esse trecho. A comparação ignora diferenças entre maiúsculas e minúsculas para letras sem acento; por exemplo, `ana` encontra `Ana`, mas não necessariamente variações com acentuação diferente.
