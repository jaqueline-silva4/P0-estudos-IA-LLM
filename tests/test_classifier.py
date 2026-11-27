import pytest

from unittest.mock import MagicMock
from src.classifier import preparar_prompt, classificar_solicitacao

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

    resultado = classificar_solicitacao(client, "Não consigo acessar minha conta.")

    assert resultado == "Categoria: Acesso\nPrioridade: Alta"
    client.models.generate_content.assert_called_once()

def test_classificar_solicitacao_vazia():
    client = MagicMock()
    with pytest.raises(ValueError, match="não pode estar vazia"):
        classificar_solicitacao(client, "")
    client.models.generate_content.assert_not_called()

def test_classificar_solicitacao_resposta_vazia():
    client = MagicMock()
    client.models.generate_content.return_value.text = "   "
    with pytest.raises(ValueError, match="resposta vazia"):
        classificar_solicitacao(client, "Não consigo acessar minha conta.")


