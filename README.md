# P0 - Primeiro Fluxo com LLM

Repositório destinado ao desenvolvimento de uma aplicação em Python que utiliza um Modelo de Linguagem (LLM) para resolver um problema textual real, com foco em integração com APIs, organização do código, tratamento de erros e execução reproduzível.

## Sobre o projeto

O projeto consiste em um classificador de solicitações de suporte de atendimento. A aplicação recebe uma mensagem textual e utiliza o modelo **Google Gemini** para identificar sua categoria e prioridade.

O objetivo é auxiliar na triagem e organização dos atendimentos, facilitando a identificação do tipo de solicitação e do nível de urgência.

## Público-alvo

Equipes de suporte e atendimento que desejam organizar solicitações.

## Funcionalidades

- Receber solicitações de suporte pelo terminal.
- Classificar mensagens utilizando o Google Gemini.
- Identificar a categoria da solicitação.
- Definir o nível de prioridade.
- Validar o formato e os valores retornados pelo modelo.
- Tratar erros relacionados à autenticação, limites da API, indisponibilidade do serviço e falhas de comunicação.
- Rejeitar entradas vazias.
- Executar testes automatizados para verificar o comportamento da aplicação.

### Categorias disponíveis

- Cobrança
- Acesso
- Dúvida
- Bug
- Solicitação
- Suporte Técnico
- Cancelamento
- Outros

### Níveis de prioridade

| Prioridade | Descrição |
|---|---|
| Baixa | Situação sem urgência ou impacto significativo. |
| Média | Situação que exige atenção, mas não impede a continuidade do serviço. |
| Alta | Situação que impede uma atividade importante ou causa grande impacto. |

## Tecnologias utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento.
- **Google Gemini:** modelo de linguagem utilizado para classificar as solicitações.
- **Google Gen AI SDK:** biblioteca para integração com a API Gemini.
- **python-dotenv:** carregamento de variáveis de ambiente a partir do arquivo `.env`.
- **pytest:** execução dos testes automatizados.

## Estrutura do projeto

```text
P0-estudos-IA-LLM/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   └── classifier.py
│
├── tests/
│   ├── test_config.py
│   └── test_classifier.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Organização dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `src/main.py` | Ponto de entrada da aplicação e interação com o usuário pelo terminal. |
| `src/config.py` | Carregamento e validação das configurações necessárias para acessar a API Gemini. |
| `src/classifier.py` | Preparação do prompt, comunicação com o Gemini e validação da resposta. |
| `tests/test_config.py` | Testes relacionados ao carregamento das configurações. |
| `tests/test_classifier.py` | Testes da classificação, validação das respostas e tratamento de erros. |
| `requirements.txt` | Lista de dependências necessárias para executar o projeto. |
| `.env.example` | Exemplo de configuração da variável de ambiente. |

## Como executar o projeto

### 1. Pré-requisitos

Antes de começar, é necessário ter:

- Python instalado.
- Git instalado.
- Acesso à internet.
- Uma chave de API do Google Gemini.

A chave pode ser obtida no [Google AI Studio](https://aistudio.google.com/apikey).

### 2. Clonar o repositório

Abra o terminal e execute:

```bash
git clone https://github.com/jaqueline-silva4/P0-estudos-IA-LLM.git
```

Entre na pasta do projeto:

```bash
cd P0-estudos-IA-LLM
```

### 3. Criar um ambiente virtual

O ambiente virtual permite instalar as dependências do projeto sem interferir em outras instalações Python do computador.

```bash
python -m venv .venv
```

Ative o ambiente virtual:

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Git Bash):**

```bash
source .venv/Scripts/activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
python -m pip install -r requirements.txt
```

### 5. Configurar a chave da API

Na raiz do projeto, crie um arquivo chamado `.env`.

Você pode utilizar o arquivo `.env.example` como referência, copiando seu conteúdo para o novo arquivo.

Adicione sua chave:

```env
GEMINI_API_KEY=sua_chave_aqui
```

Substitua `sua_chave_aqui` pela chave obtida no Google AI Studio.

**Importante:** o arquivo `.env` contém informações sensíveis e não deve ser compartilhado nem enviado ao GitHub. O `.gitignore` deve impedir que esse arquivo seja versionado.

### 6. Executar a aplicação

Na raiz do projeto, com o ambiente virtual ativado, execute:

```bash
python -m src.main
```

Digite uma solicitação quando o terminal apresentar a mensagem:

```text
Digite sua solicitação:
```

A aplicação enviará o texto ao Gemini e exibirá a classificação retornada.

## Exemplo de utilização

O exemplo abaixo é ilustrativo. A classificação e a prioridade efetivamente retornadas dependem da análise realizada pelo modelo.

### Exemplo - Problema de acesso

**Entrada:**

```text
Não consigo acessar minha conta, mesmo após redefinir minha senha.
```

**Saída esperada:**

```text
Resultado da classificação:
Categoria: Acesso
Prioridade: Alta
```

## Tratamento de erros

A aplicação possui validações e mensagens para situações como:

- Solicitação vazia.
- Chave da API ausente ou inválida.
- Limite de solicitações da API atingido.
- Serviço Gemini temporariamente indisponível.
- Tempo limite de comunicação excedido.
- Falhas de conexão com a API.
- Respostas vazias ou em formato inválido.

Esses tratamentos ajudam a apresentar mensagens mais compreensíveis ao usuário, evitando que erros técnicos sejam exibidos diretamente durante a execução.

## Executar os testes

O projeto utiliza o `pytest` para verificar o funcionamento das configurações, da classificação e dos tratamentos de erros.

Com o ambiente virtual ativado, execute na raiz do projeto:

```bash
python -m pytest -v
```

Os testes automatizam diferentes cenários, incluindo respostas válidas, entradas vazias, categorias inválidas e falhas na comunicação com a API.

## Autor

**Jaqueline da Silva Miranda**

Projeto desenvolvido como parte do percurso de estudos no programa de capacitação TrendsIA, no projeto **P0 - Primeiro Fluxo com LLM**.