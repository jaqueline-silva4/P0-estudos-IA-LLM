# P0 - Primeiro Fluxo com LLM

Repositório destinado ao desenvolvimento de uma aplicação em Python que utiliza um Modelo de Linguagem (LLM) para resolver um problema textual real, com foco em integração com APIs, organização do código, tratamento de erros, testes e execução reproduzível.

## Sobre o projeto

O projeto consiste em um classificador de solicitações de suporte de atendimento. A aplicação recebe uma mensagem textual pelo terminal e utiliza o modelo de linguagem Google Gemini para identificar sua categoria e prioridade.

O objetivo é auxiliar na triagem e organização dos atendimentos, facilitando a identificação do tipo de solicitação e do nível de urgência.

## Problema escolhido

Em equipes de suporte, diferentes solicitações podem chegar em formato textual, exigindo análise para identificar o assunto e o nível de prioridade.

A classificação manual pode demandar tempo e dificultar a organização dos atendimentos. A solução proposta automatiza uma etapa inicial dessa triagem.

## Público-alvo

Equipes de suporte e atendimento que desejam organizar solicitações recebidas e facilitar a identificação de categorias e prioridades.

## Justificativa para utilização de um LLM

Um Modelo de Linguagem é adequado para este problema porque permite interpretar mensagens escritas em linguagem natural, identificar seu contexto e classificá-las de acordo com categorias e níveis de prioridade previamente definidos.

O Google Gemini foi escolhido por disponibilizar uma API que permite integrar a capacidade de interpretação textual à aplicação Python.

A utilização do LLM não elimina a necessidade de validação. A aplicação verifica se a resposta retornada possui as categorias e prioridades esperadas.

## Funcionamento da solução

O fluxo de execução da aplicação é:

1. O usuário informa uma solicitação pelo terminal.
2. A aplicação verifica se a entrada não está vazia.
3. As configurações de acesso ao Gemini são carregadas.
4. A mensagem é enviada ao modelo por meio de um prompt.
5. O Gemini retorna uma categoria e uma prioridade.
6. A aplicação valida a resposta.
7. O resultado é exibido no terminal.
8. Logs registram eventos importantes da execução, sem armazenar o conteúdo da solicitação ou a chave da API.

## Funcionalidades

- Receber solicitações de suporte pelo terminal.
- Classificar mensagens utilizando o Google Gemini.
- Identificar a categoria da solicitação.
- Definir o nível de prioridade.
- Validar o formato e os valores retornados pelo modelo.
- Configurar o modelo, a temperatura e o limite de tokens por variáveis de ambiente.
- Tratar erros relacionados à autenticação, limites da API, indisponibilidade do serviço e falhas de comunicação.
- Rejeitar entradas vazias.
- Registrar eventos da aplicação por meio de logs.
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

## Limites do projeto

A aplicação possui as seguintes limitações:

- Funciona somente pelo terminal.
- Depende de acesso à internet para realizar chamadas ao Gemini.
- Depende de uma chave de API válida.
- A classificação depende da interpretação realizada pelo modelo e pode apresentar resultados incorretos.
- Não possui banco de dados para armazenar solicitações.
- Não possui interface gráfica ou integração com sistemas reais de atendimento.
- Não realiza encaminhamento automático de chamados para equipes.
- A prioridade atribuída pelo modelo não substitui uma avaliação humana em situações críticas.

## Tecnologias utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento.
- **Google Gemini:** modelo de linguagem utilizado para classificar as solicitações.
- **Google Gen AI SDK (`google-genai`):** biblioteca para integração com a API Gemini.
- **python-dotenv:** carregamento de variáveis de ambiente a partir do arquivo `.env`.
- **pytest:** execução dos testes automatizados.
- **logging:** registro de eventos da execução da aplicação.

### Versões utilizadas

O projeto foi desenvolvido e testado utilizando as seguintes versões:

| Tecnologia | Versão |
|---|---|
| Python | 3.14.6 |
| Google Gen AI SDK (`google-genai`) | 3.3.0 |
| python-dotenv | 1.2.4 |
| pytest | 9.2.0 |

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
├── RELATORIO_EXECUCAO.md
└── requirements.txt
```

### Organização dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `src/__init__.py` | Define a pasta src como pacote python. |
| `src/main.py` | Ponto de entrada da aplicação, interação com o usuário e registro dos logs. |
| `src/config.py` | Carregamento e validação das configurações necessárias para acessar a API Gemini. |
| `src/classifier.py` | Preparação do prompt, comunicação com o Gemini e validação da resposta. |
| `tests/test_config.py` | Testes relacionados ao carregamento e à validação das configurações. |
| `tests/test_classifier.py` | Testes da classificação, validação das respostas e tratamento de erros. |
| `requirements.txt` | Lista de dependências necessárias para executar o projeto. |
| `.env.example` | Exemplo das variáveis de ambiente utilizadas na configuração. |
| `.gitignore` | Arquivos e diretórios que não devem ser versionados. |
| `RELATORIO_EXECUCAO.md` | Relatório resumido da execução, decisões, testes e aprendizados do projeto. |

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

Utilize o arquivo `.env.example` como referência, copiando seu conteúdo para o novo arquivo.

Configure as variáveis:

```env
GEMINI_API_KEY=sua_chave_aqui

GEMINI_MODEL=gemini-3.5-flash-lite
GEMINI_TEMPERATURE=0.2
GEMINI_MAX_OUTPUT_TOKENS=256
```

Substitua `sua_chave_aqui` pela chave obtida no Google AI Studio.

#### Configurações disponíveis

| Variável | Descrição | Valor padrão |
|---|---|---|
| `GEMINI_API_KEY` | Chave de acesso à API Gemini. | Obrigatória |
| `GEMINI_MODEL` | Modelo Gemini utilizado na classificação. | `gemini-3.5-flash-lite` |
| `GEMINI_TEMPERATURE` | Parâmetro que controla a variabilidade da geração. | `0.2` |
| `GEMINI_MAX_OUTPUT_TOKENS` | Limite máximo de tokens na resposta gerada. | `256` |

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

### Exemplo — Problema de acesso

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

### Exemplo de entrada vazia

Quando o usuário não informa uma solicitação, a aplicação identifica a entrada vazia, registra um aviso no log e apresenta uma mensagem de erro.

**Entrada:**

```text
Digite sua solicitação:
```

**Saída:**

```text
WARNING - Solicitação vazia recebida.

Erro: a solicitação não pode ser vazia.
```

Esse comportamento evita que solicitações sem conteúdo sejam enviadas ao modelo Gemini.

## Configuração e acesso ao LLM

A integração com o Google Gemini é realizada por meio do Google Gen AI SDK.

A chave da API é carregada a partir da variável de ambiente `GEMINI_API_KEY`, utilizando o `python-dotenv`.

O modelo e os parâmetros de geração podem ser alterados por meio das variáveis de ambiente, sem necessidade de modificar o código principal da aplicação.

A aplicação utiliza chamadas reais ao Gemini durante sua execução normal.

## Testes reais e simulados

O projeto possui testes automatizados e validações realizadas com a API real.

### Testes simulados

Os testes automatizados utilizam mocks para simular respostas do Gemini e situações de erro.

Eles verificam:

- Configuração da chave da API.
- Configuração do modelo e dos parâmetros de geração.
- Validação de temperatura e limite de tokens.
- Classificação com resposta válida.
- Entrada vazia.
- Resposta vazia.
- Categoria ou prioridade inválida.
- Chave da API inválida.
- Limite de solicitações atingido.
- Serviço temporariamente indisponível.
- Tempo limite excedido.
- Falhas de comunicação.

Os testes simulados não realizam chamadas reais à API Gemini e não consomem a cota do serviço.

### Teste real

Foi realizada uma execução manual da aplicação utilizando a API real do Gemini.

Entrada:

```text
não consigo acessar minha conta
```

Resultado obtido:

```text
Categoria: Acesso
Prioridade: Alta
```

A execução apresentou uma resposta HTTP `200 OK`, indicando que a requisição foi processada com sucesso.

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

## Logs de execução

A aplicação utiliza o módulo `logging` do Python para registrar eventos importantes durante sua execução.

Os registros incluem:

- Inicialização da aplicação.
- Recebimento de uma solicitação.
- Solicitação vazia.
- Conclusão da classificação.
- Falhas de validação.
- Erros inesperados.

Os logs são exibidos no terminal e incluem data, horário e nível de severidade.

O conteúdo das solicitações e a chave da API não são registrados pelos logs implementados na aplicação.

## Executar os testes

O projeto utiliza o `pytest` para verificar o funcionamento das configurações, da classificação e dos tratamentos de erros.

Com o ambiente virtual ativado, execute na raiz do projeto:

```bash
python -m pytest -v
```

Na versão atual, foram executados **19 testes automatizados, todos passando**.

Os testes verificam diferentes cenários de sucesso e falha e não exigem uma chamada real ao Gemini.

## Limitações conhecidas

- A aplicação depende da disponibilidade da API Gemini.
- O modelo pode interpretar uma solicitação de maneira diferente da esperada.
- Os resultados precisam ser avaliados por uma pessoa em situações que exigem maior precisão.
- Não existe persistência das solicitações classificadas.
- Não há interface gráfica nem integração com sistemas externos de atendimento.
- A execução dos testes automatizados não substitui a validação manual da aplicação em um ambiente configurado com uma chave real da API.

## Vídeo de apresentação

Link do vídeo: **[Adicionar link após a publicação do vídeo]**

## Autor

**Jaqueline da Silva Miranda**

Projeto desenvolvido como parte do percurso de estudos no programa de capacitação TrendsIA, no projeto **P0 - Primeiro Fluxo com LLM**.
