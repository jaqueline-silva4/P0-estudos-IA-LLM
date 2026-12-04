import httpx2
import re

from google.genai.errors import APIError, ClientError, ServerError

def preparar_prompt(solicitacao):
    """Prepara as instruções enviadas ao Gemini"""

    return f"""
Você é um classficador de solicitações de suporte de atendimento.

Analise a mensagem do usuário e classifique em uma categoria.

1.Uma categoria:
- Cobrança
- Acesso
- Dúvida
- Bug 
- Solicitação
- Suporte Técnico
- Cancelamento
- Outros

2. Uma prioridade:
-Baixa
-Média
-Alta

Critérios da classificação:

- Cobrança: pagamentos, faturas, valores, boletos, cobranças.
- Acesso: login, senha, permissão, autenticação.
- Dúvida: perguntas, esclarencimentos.
- Bug: erros, comportamentos inesperados.
- Solicitação: pedidos de serviços, alterações.
- Suporte técnico: problemas com dispositivos, configurações, instalações.
- Cancelamento: encerramento de pedidos ou serviços.
- Outros: mensagens que não se encaixam nas categorias acima.

Prioridade:

-Baixa: situação sem urgência ou de impacto signicativo.
-Média: situação que exige atenção, mas que pode continuar utilizando o serviço.
-Alta: situação que impede uma atividade importante ou causa grande impacto significativo.

Observação: 
Não considere automaticamente toda reclamação como prioridade alta.
Não invente outras categorias que não estejam na mensagem.

Retorne neste formato:

Categoria: [categoria]
Prioridade: [prioridade]

Mensagem do Usuário: {solicitacao}
"""

def validar_resposta(resposta):
    """Valida a categoria e a prioridade retornadas pelo Gemini."""

    categorias_validas = [
        "Cobrança",
        "Acesso",
        "Dúvida",
        "Bug",
        "Solicitação",
        "Suporte Técnico",
        "Cancelamento",
        "Outros"
    ]

    prioridades_validas = [
        "Baixa",
        "Média",
        "Alta"
    ]

    categoria = re.search(
        r"(?im)^Categoria:\s*(.+?)\s*$",
        resposta
    )

    prioridade = re.search(
        r"(?im)^Prioridade:\s*(.+?)\s*$",
        resposta
    )

    if not categoria or not prioridade:
        raise ValueError(
            "O Gemini retornou uma resposta em formato inválido."
        )

    if categoria.group(1).casefold() not in [
        item.casefold() for item in categorias_validas
    ]:
        raise ValueError("O Gemini retornou uma categoria inválida.")

    if prioridade.group(1).casefold() not in [
        item.casefold() for item in prioridades_validas
    ]:
        raise ValueError("O Gemini retornou uma prioridade inválida.")

    return resposta.strip()

def classificar_solicitacao(cliente, modelo, configuracao_geracao, solicitacao):
    """Envia uma solicitação para o Gemini e retorna sua classificação."""

    if not solicitacao or not solicitacao.strip():
        raise ValueError("A solicitação não pode estar vazia.")

    prompt = preparar_prompt(solicitacao)

    try:
        resposta = cliente.models.generate_content(
            model=modelo, contents=prompt, config=configuracao_geracao
        )

    except ClientError as erro:
        if erro.code in (401, 403):
            raise ValueError("Chave da API Gemini inválida ou sem permissão.") from erro

        elif erro.code == 429:
            raise ValueError("Limite de solicitações do Gemini atingido. "
                     "Tente novamente mais tarde.") from erro

        else:
            raise ValueError("Não foi possível processar a solicitação na API gemimi.") from erro

    except ServerError as erro:
        raise ValueError("O serviço Gemini está temporariamente indisponível. "
                 "Tente novamente mais tarde.") from erro

    except httpx2.TimeoutException as erro:
        raise ValueError("A solicitação excedeu o tempo limite. Tente novamente.") from erro

    except httpx2.RequestError as erro:
        raise ValueError("Falha na comunicação com o Gemini. "
                         "Verifique sua conexão com a internet.") from erro

    except APIError as erro:
        raise ValueError("Ocorreu um erro inesperado ao consultar a API Gemini.") from erro

    if not resposta or not resposta.text or not resposta.text.strip():
        raise ValueError("O Gemini retornou uma resposta vazia.")

    return validar_resposta(resposta.text)

