<p align="center">
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" width="90" alt="Python Logo" />
  &nbsp;&nbsp;&nbsp;
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/fastapi/fastapi-original.svg" width="90" alt="FastAPI Logo" />
  &nbsp;&nbsp;&nbsp;
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/postgresql/postgresql-original.svg" width="90" alt="PostgreSQL Logo" />
  &nbsp;&nbsp;&nbsp;
  <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/docker/docker-original.svg" width="90" alt="Docker Logo" />
</p>

<h1 align="center">Client Asset Manager API</h1>

<p align="center">
  API para gestão de clientes e integração de Webhooks via Pipefy
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/PostgreSQL-336791?style=for-the-badge&logo=postgresql&logoColor=white" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Alembic-Migrations-CC0200?style=for-the-badge&logo=alembic&logoColor=white" />
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" />
</p>

---

## Descrição

---

O Client Asset Manager API é um serviço backend desenvolvido para a gestão de cadastro de clientes e sua integração simulada e automatizada com o Pipefy.

A plataforma foi projetada seguindo os princípios da **Clean Architecture** e do **Domain-Driven Design (DDD)**, separando claramente as camadas de acesso a dados (Models), validação (Schemas) e regras de negócio (Services).

No contexto das operações, a API permite a criação de novos clientes e simula o disparo de uma *mutation* GraphQL para a criação de um Card no Pipefy. O grande diferencial do sistema está no seu motor de processamento de Webhooks: ele escuta eventos enviados pelo Pipefy e aplica regras de negócio dinâmicas, classificando automaticamente a prioridade do cliente (Alta Prioridade para patrimônios iguais ou superiores a R$ 200.000,00). 

Para garantir resiliência e integridade, a API conta com travas de segurança rigorosas, incluindo validação de formato de e-mail e uma mecânica de **Idempotência** via banco de dados, que barra silenciosamente o reprocessamento de webhooks duplicados (`event_id` já registrados).

---

## Tecnologias Utilizadas

* **Linguagem:** Python 3.11
* **Framework Web:** FastAPI
* **ORM e Banco de Dados:** SQLAlchemy e PostgreSQL
* **Validação:** Pydantic
* **Migrações:** Alembic
* **Testes:** Pytest (com banco SQLite em memória)
* **Infraestrutura:** Docker e Docker Compose

---

## Instalação e Execução (Local)

A aplicação foi totalmente conteinerizada para garantir que rode em qualquer ambiente sem necessidade de configurações complexas.

### 1. Subindo a infraestrutura com Docker Compose

Na raiz do projeto, onde se encontra o arquivo `docker-compose.yml`, execute:

```bash
docker-compose up -d --build
```

Este comando irá:

* Baixar a imagem do PostgreSQL e subir o banco de dados.
* Construir a imagem da API em Python.
* Executar as migrações automáticas do Alembic para criar as tabelas.
* Expor a aplicação na porta `8000`.

### 2. Acessando a Documentação (Swagger)

Com os containers em execução, acesse a documentação interativa gerada automaticamente pelo FastAPI:

`http://localhost:8000/docs`

### 3. Execução dos Testes Automatizados (Pytest)

Os testes foram escritos utilizando o **Pytest** e um banco de dados **SQLite em memória**, garantindo que não interfiram nos dados de produção.

Para executá-los, ative o ambiente virtual Python.

#### Windows

```bash
.\venv\Scripts\activate
```

#### Linux/macOS

```bash
source venv/bin/activate
```

Após a ativação (você verá `(venv)` no início da linha do terminal), execute:

```bash
pytest tests/ -v
```

---

## Exemplos de Requisição (cURL)

Após iniciar os containers com:

```bash
docker-compose up -d --build
```

verifique se a API está em execução acessando a documentação Swagger:

`http://localhost:8000/docs`

Se a página abrir normalmente, significa que a API está pronta para receber requisições.

### Como executar os comandos cURL

Os exemplos abaixo devem ser executados em um terminal separado daquele utilizado para iniciar os containers.

Abra um novo terminal e execute os comandos normalmente. Como a porta `8000` do container foi exposta para sua máquina local, as requisições podem ser enviadas para:

```text
http://localhost:8000
```

Você pode utilizar:

* Terminal do Linux
* Terminal do macOS
* Git Bash (Windows)
* Prompt de Comando (CMD)
* Windows Terminal

### Verificando se a API está respondendo

Antes de testar os endpoints principais, você pode verificar se o servidor está acessível:

```bash
curl http://localhost:8000/docs
```

Se a API estiver funcionando, será retornado o conteúdo HTML da documentação Swagger.

---

### 1. Criar um Cliente (`POST /clientes`)

Execute o comando abaixo:

```bash
curl -X POST "http://localhost:8000/clientes" -H "accept: application/json" -H "Content-Type: application/json" -d "{\"cliente_nome\":\"João Silva\",\"cliente_email\":\"joao@email.com\",\"tipo_solicitacao\":\"Abertura de Conta\",\"valor_patrimonio\":250000.0}"
```

Se a operação for realizada com sucesso, a API retornará os dados do cliente criado em formato JSON.

---

### 2. Processar Webhook do Pipefy (`POST /webhooks`)

> **Importante:** utilize o mesmo e-mail cadastrado anteriormente para que a regra de negócio possa localizar o cliente.

Execute o comando abaixo:

```bash
curl -X POST "http://localhost:8000/webhooks" -H "accept: application/json" -H "Content-Type: application/json" -d "{\"event_id\":\"evento_xyz_123\",\"card_id\":\"card_998877\",\"cliente_email\":\"joao@email.com\",\"timestamp\":\"2023-10-27T10:00:00Z\"}"
```

Após o processamento, a API aplicará a regra de classificação de prioridade e registrará o `event_id` para evitar reprocessamentos futuros do mesmo webhook.

---

## Arquitetura do Projeto

O projeto foi desenvolvido seguindo os princípios da **Clean Architecture** e do **Domain-Driven Design (DDD)**, promovendo desacoplamento, testabilidade e facilidade de manutenção.

```text
app/
├── models/         # Entidades e mapeamentos do banco
├── schemas/        # Validação de entrada e saída
├── services/       # Regras de negócio
├── repositories/   # Persistência de dados
├── api/            # Rotas e endpoints
├── core/           # Configurações gerais
└── main.py         # Ponto de entrada da aplicação
```

### Fluxo de Processamento

1. O cliente envia uma solicitação para a API.
2. A API valida os dados utilizando Pydantic.
3. As regras de negócio são processadas pela camada de Services.
4. Os dados são persistidos no PostgreSQL através do SQLAlchemy.
5. O sistema simula a criação de um Card no Pipefy.
6. Quando um Webhook é recebido:

   * O sistema verifica a idempotência através do `event_id`.
   * Identifica o cliente correspondente.
   * Avalia o patrimônio informado.
   * Atualiza a prioridade automaticamente.

---

## Visão de Produção (AWS)

Pensando em um ambiente corporativo real que exija alta disponibilidade e escalabilidade, a arquitetura deste projeto poderia evoluir para uma solução baseada em serviços gerenciados da AWS.

### Computação — AWS Lambda + API Gateway

O processamento de webhooks possui carga imprevisível. A utilização de funções serverless permite escalabilidade automática, sem necessidade de provisionamento manual de servidores.

### Banco de Dados — Amazon RDS

O PostgreSQL poderia ser migrado para o Amazon RDS com configuração Multi-AZ, fornecendo:

* Backups automáticos.
* Alta disponibilidade.
* Recuperação de desastres.
* Monitoramento integrado.

### Controle de Idempotência — Amazon DynamoDB

Os registros de `event_id` poderiam ser armazenados em uma tabela DynamoDB, aproveitando:

* Leitura extremamente rápida.
* Baixa latência.
* Escalabilidade horizontal automática.

### Segurança — AWS IAM

Toda a comunicação entre os serviços seria protegida por políticas IAM seguindo o princípio de menor privilégio.

---

## Funcionalidades Implementadas

* Cadastro de clientes.
* Validação de e-mails.
* Integração simulada com Pipefy.
* Recebimento de Webhooks.
* Classificação automática de prioridade.
* Controle de idempotência.
* Persistência em PostgreSQL.
* Migrações com Alembic.
* Testes automatizados.
* Containerização com Docker.
