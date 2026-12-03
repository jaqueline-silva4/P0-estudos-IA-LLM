# Relatório de Execução — P0: Primeiro Fluxo com LLM

## 1. Evolução do Projeto

### 1.1 Nível Básico
No nível básico, foi desenvolvida a primeira versão do classificador de solicitações utilizando a API do google gemini. Foram implementados: entrada de solicitações por meio do terminal; classificação por categoria e prioridade; integração com a API Gemini e configuração da chave de API por meio da variável de ambiente.

### 1.2 Nível Intermediário
No nível intermediário, o projeto foi reorganizado para melhorar sua estrutura e manutenção. Foram implementados: separação das responsabilidades entre os módulos; validação das entradas e respostas do modelo; tratamente de erros da API e testes automatizados com pytest.

### 1.3 Nível Avançado
No nível avançado, foram adicionadas melhorias na configuração e execução da aplicação. Foram implementados: configuração do modelo Gemini por variável de ambiente; configuração da temperatura e do limite de tokens; registro de eventos por meio de logging; ampliação dos testes automatizados e documentação das dependências e versões utilizadas.

## 2. Decisões Técnicas

### 2.1 Utilização do Google Gemini
**Decisão:** utilizar o google Gemini como modelo de linguagem.

**Alternativa considerada:** desenvolvimento de um classificador baseado em regras ou utilização de outro provedor de LLM.

**Justificativa:** O Gemini permite interpretar solicitações textuais e realizar classificação utilizando uma API, atendendo ao objetivo do projeto.

### 2.2 Testes automatizados
**Decisão:** utilizar pytest e mocks nos testes.

**Justificativa:** os testes permitem verificar o comportamento da aplicação sem depender de chamadas reais à API em cada execução.

### 2.3 Organização do código
**Decisão:** separar a aplicação em módulos.

**Justificativa:** separar a configuração, classificação e execução facilita a manutenção, os testes e a compreensão do código.

## 4. Testes e Resultados

Os testes automatizados foram realizados utilizando a biblioteca pytest. Foram verificados cenários de sucesso, validação de entradas e respostas, falhas de autenticação, indisponibilidade do serviço, timeout, falhas de conexão e erros de configuração.

A execução da suíte de testes foi realizada por meio do comando:

```bash
python -m pytest -v
```

Todos os 19 testes executados apresentaram resultado aprovado (`PASSED`).

### 4.1 Testes do arquivo tests/test_classifier.py

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
| :---- | :------------------ | :----------------- | :--------------- |
| `test_preparar_prompt` | Preparação do prompt utilizado para enviar a solicitação ao modelo | Gerar um prompt contendo as instruções necessárias para a classificação | Aprovado (PASSED) |
| `test_classificar_solicitacao_com_sucesso` | Solicitação válida com resposta adequada do modelo | Retornar a categoria e a prioridade da solicitação | Aprovado (PASSED) |
| `test_classificar_solicitacao_vazia` | Solicitação sem conteúdo textual | Identificar a entrada vazia e gerar um erro de validação | Aprovado (PASSED) |
| `test_classificar_solicitacao_resposta_vazia` | Modelo retorna uma resposta vazia | Identificar a ausência de conteúdo e tratar o erro adequadamente | Aprovado (PASSED) |
| `test_classificar_solicitacao_chave_invalida[401]` | API retorna erro HTTP 401, relacionado à autenticação | Tratar o erro de autenticação e apresentar uma mensagem adequada | Aprovado (PASSED) |
| `test_classificar_solicitacao_chave_invalida[403]` | API retorna erro HTTP 403, relacionado à autorização | Tratar o erro de acesso e apresentar uma mensagem adequada | Aprovado (PASSED) |
| `test_classificar_solicitacao_limite_atingido` | API informa que o limite de utilização foi atingido | Identificar o limite excedido e tratar a falha | Aprovado (PASSED) |
| `test_classificar_solicitacao_servico_indisponivel` | Serviço da API indisponível | Tratar a indisponibilidade do serviço | Aprovado (PASSED) |
| `test_classificar_solicitacao_timeout` | A comunicação com a API excede o tempo limite | Identificar o timeout e tratar o erro | Aprovado (PASSED) |
| `test_classificar_solicitacao_falha_conexao` | Ocorre uma falha de conexão durante a comunicação com a API | Tratar a falha de comunicação e apresentar uma mensagem adequada | Aprovado (PASSED) |
| `test_validar_resposta_sucesso` | Resposta contendo categoria e prioridade válidas | Aceitar a resposta do modelo | Aprovado (PASSED) |
| `test_validar_resposta_categoria_invalida` | Resposta contendo uma categoria não permitida | Identificar a categoria inválida e rejeitar a resposta | Aprovado (PASSED) |
| `test_validar_resposta_prioridade_invalida` | Resposta contendo uma prioridade não permitida | Identificar a prioridade inválida e rejeitar a resposta | Aprovado (PASSED) |

### 4.2 Testes do arquivo tests/test_config.py

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
| :---- | :------------------ | :----------------- | :--------------- |
| `test_configuracao_sem_chave` | Variável `GEMINI_API_KEY` ausente | Informar que a chave da API é obrigatória | Aprovado (PASSED) |
| `test_configuracao_com_chave` | Chave da API configurada corretamente | Criar o cliente Gemini e carregar as configurações de geração | Aprovado (PASSED) |
| `test_configuracao_temperature_invalida` | Temperatura configurada com valor não numérico | Identificar o valor inválido e gerar um erro de configuração | Aprovado (PASSED) |
| `test_configuracao_temperatura_fora_do_intervalo` | Temperatura abaixo de 0 ou acima de 2 | Rejeitar o valor fora do intervalo permitido | Aprovado (PASSED) |
| `test_configuracao_limite_tokens_invalido` | Limite de tokens configurado com valor não numérico | Identificar o valor inválido e gerar um erro de configuração | Aprovado (PASSED) |
| `test_configuracao_limite_tokens_nao_positivo` | Limite de tokens igual ou inferior a zero | Rejeitar o valor não positivo | Aprovado (PASSED) |

### 4.3 Resultado Geral

| Descrição | Resultado |
| :-------- | :-------- |
| Total de testes automatizados | 19 |
| Testes aprovados | 19 |
| Testes com falha | 0 |
| Resultado da execução | Sucesso |

Além dos testes automatizados, foi realizada uma execução manual utilizando a API real do Google Gemini.

**Entrada utilizada:**

```text
não consigo acessar minha conta
```

**Resultado obtido:**

```text
Categoria: Acesso
Prioridade: Alta
```

A chamada à API foi concluída com sucesso, retornando uma resposta válida para a solicitação informada.

## 5. Problemas Encontrados e Tratamento

Durante o desenvolvimento, foram encontrados problemas relacionados à integração com a API Gemini e à organização dos módulos Python.

### 5.1 Erro no Parâmetro da Chamada à API

Durante a integração com o Gemini, ocorreu um erro devido à utilização de um argumento incorreto na chamada de geração de conteúdo.

**Como foi identificado:** o problema foi identificado por meio da mensagem de erro apresentada durante a execução da aplicação.

**Como foi tratado:** o argumento utilizado na chamada foi corrigido para `contents`, conforme esperado pelo SDK do Google Gen AI.

**Resultado:** a aplicação voltou a realizar a chamada ao modelo corretamente.

### 5.2 Problemas de Importação dos Módulos

Durante a reorganização do projeto, ocorreram problemas relacionados à importação dos módulos Python.

**Como foi identificado:** foram observadas mensagens de erro de importação durante a execução da aplicação.

**Como foi tratado:** os imports foram ajustados para utilizar a estrutura de pacote, como `from src.config import carregar_configuracao`.

**Resultado:** a aplicação passou a ser executada corretamente por meio do comando `python -m src.main`.

### 5.3 Problemas na Organização dos Testes

Durante a criação dos testes de configuração, foi identificado um problema de indentação que fazia com que algumas funções de teste ficassem aninhadas indevidamente.

**Como foi identificado:** a estrutura do arquivo de testes foi revisada após a execução do pytest.

**Como foi tratado:** a indentação das funções foi corrigida, permitindo que os testes fossem reconhecidos e executados individualmente.

**Resultado:** os testes passaram a ser executados corretamente, totalizando 19 testes aprovados.

## 6. Uso de Inteligência Artificial

A Inteligência Artificial foi utilizada como ferramenta de apoio durante o desenvolvimento do projeto.

A ferramenta ChatGPT foi utilizada para auxiliar na compreensão de conceitos, na organização do código, na identificação e correção de erros, na elaboração de testes automatizados e na documentação da aplicação.

As sugestões fornecidas foram analisadas e adaptadas conforme as necessidades do projeto. As alterações foram verificadas por meio da execução da aplicação, da análise das mensagens de erro e da realização dos testes automatizados.

O uso da Inteligência Artificial contribuiu para o aprendizado, mas a validação do código e dos resultados foi realizada por meio de testes e execução prática.

## 7. Reflexão Final

O desenvolvimento do projeto P0 contribuiu para ampliar os conhecimentos em Python e na integração de aplicações com modelos de linguagem.

Ao longo dos níveis básico, intermediário e avançado, foi possível compreender melhor a importância da organização do código, da separação de responsabilidades, da configuração por variáveis de ambiente, do tratamento de erros e da realização de testes automatizados.

Também foi possível desenvolver habilidades relacionadas à identificação e resolução de problemas, à utilização de bibliotecas externas e à documentação de projetos.

Como possibilidades de melhoria futura, podem ser consideradas a implementação de uma interface gráfica, a persistência das solicitações classificadas, a ampliação das categorias de atendimento e a criação de mecanismos para avaliar a qualidade das classificações geradas pelo modelo.





