import pytest
import httpx2

from unittest.mock import MagicMock
from google.genai.errors import ClientError, ServerError
from src.classifier import preparar_prompt, classificar_solicitacao, validar_resposta

MODELO_TESTE = "gemini-teste"
CONFIGURACAO_TESTE = MagicMock()

def executar_classificacao(cliente, solicitacao):
    return classificar_solicitacao(cliente, MODELO_TESTE, CONFIGURACAO_TESTE, solicitacao)

def test_preparar_prompt():
    solicitacao = "Não consigo acessar minha conta."

    prompt = preparar_prompt(solicitacao)

    assert solicitacao in prompt
    assert "Categoria:" in prompt
    assert "Prioridade:" in prompt

def test_classificar_solicitacao_com_sucesso():
    client = MagicMock()
    client.models.generate_content.return_value.text = (
        "Categoria: Acesso\nPrioridade: Alta"
    )

    resultado = executar_classificacao(client, "Não consigo acessar minha conta.")

    assert resultado == "Categoria: Acesso\nPrioridade: Alta"
    client.models.generate_content.assert_called_once()

    argumentos = client.models.generate_content.call_args.kwargs

    assert argumentos["model"] == MODELO_TESTE
    assert argumentos["config"] is CONFIGURACAO_TESTE

def test_classificar_solicitacao_vazia():
    client = MagicMock()
    with pytest.raises(ValueError, match="não pode estar vazia"):
        executar_classificacao(client, "")
    client.models.generate_content.assert_not_called()

def test_classificar_solicitacao_resposta_vazia():
    client = MagicMock()
    client.models.generate_content.return_value.text = "   "
    with pytest.raises(ValueError, match="resposta vazia"):
        executar_classificacao(client, "Não consigo acessar minha conta.")

@pytest.mark.parametrize("codigo", [401, 403])
def test_classificar_solicitacao_chave_invalida(codigo):
    client = MagicMock()

    client.models.generate_content.side_effect = ClientError(
        code=codigo, response_json={"error": {"message": "Erro de autenticação"}}
    )

    with pytest.raises(ValueError, match="Chave da API Gemini inválida"):
        executar_classificacao(client, "Não consigo acessar minha conta.")

def test_classificar_solicitacao_limite_atingido():
    client = MagicMock()

    client.models.generate_content.side_effect = ClientError(
        code=429, response_json={"error": {"message": "Quota exceeded"}}
    )

    with pytest.raises(ValueError, match="Limite de solicitações"):
        executar_classificacao(client, "Não consigo acessar minha conta.")

def test_classificar_solicitacao_servico_indisponivel():
    client = MagicMock()

    client.models.generate_content.side_effect = ServerError(
        code=503, response_json={"error": {"message": "Service unavailable"}}
    )

    with pytest.raises(ValueError, match="temporariamente indisponível"):
        executar_classificacao(client, "Não consigo acessar minha conta.")

def test_classificar_solicitacao_timeout():
    client = MagicMock()

    client.models.generate_content.side_effect = httpx2.ReadTimeout("Tempo limite excedido")

    with pytest.raises(ValueError, match="excedeu o tempo limite"):
        executar_classificacao(client, "Não consigo acessar minha conta.")

def test_classificar_solicitacao_falha_conexao():
    client = MagicMock()

    client.models.generate_content.side_effect = httpx2.ConnectError("Falha na conexão")

    with pytest.raises(ValueError, match="Falha na comunicação com o Gemini"):
        executar_classificacao(client, "Não consigo acessar minha conta.")

def test_validar_resposta_sucesso():
    resposta = "Categoria: Acesso\nPrioridade: Alta"
    resultado = validar_resposta(resposta)
    assert resultado == resposta

def test_validar_resposta_categoria_invalida():
    resposta = "Categoria: Financeiro\nPrioridade: Alta"

    with pytest.raises(ValueError, match="categoria inválida"):
        validar_resposta(resposta)

def test_validar_resposta_prioridade_invalida():
    resposta = "Categoria: Acesso\nPrioridade: Urgente"

    with pytest.raises(ValueError, match="prioridade inválida"):
        validar_resposta(resposta)

