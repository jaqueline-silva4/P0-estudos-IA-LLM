import os
import pytest

from unittest.mock import patch
from src.config import carregar_configuracao

def test_configuracao_sem_chave():
    with patch.dict(os.environ, {}, clear=True):
        with patch("src.config.load_dotenv"):
            with pytest.raises(ValueError, match= "GEMINI_API_KEY"):
                carregar_configuracao()

def test_configuracao_com_chave():
    variaveis = {
        "GEMINI_API_KEY": "chave-ficticia",
        "GEMINI_MODEL": "gemini-teste",
        "GEMINI_TEMPERATURE": "0.5",
        "GEMINI_MAX_OUTPUT_TOKENS": "512"
    }
    with patch.dict(os.environ, variaveis, clear=True):
        with patch("src.config.load_dotenv"):
            with patch("src.config.genai.Client") as cliente:
                with patch("src.config.types.GenerateContentConfig") as geracao:
                    resultado_cliente, modelo, configuracao = (carregar_configuracao())
                    cliente.assert_called_once_with(api_key="chave-ficticia")
                    geracao.assert_called_once_with(temperature=0.5, max_output_tokens=512)

                    assert resultado_cliente is cliente.return_value
                    assert modelo == "gemini-teste"
                    assert configuracao is geracao.return_value

def test_configuracao_temperature_invalida():
    variaveis = {"GEMINI_API_KEY": "chave-ficticia", "GEMINI_TEMPERATURE": "abc"}

    with patch.dict(os.environ, variaveis, clear=True):
        with patch("src.config.load_dotenv"):
            with pytest.raises(ValueError, match= "temperatura"):
                carregar_configuracao()

def test_configuracao_temperatura_fora_do_intervalo():
    variaveis = {"GEMINI_API_KEY": "chave-ficticia", "GEMINI_TEMPERATURE": "3"}

    with patch.dict(os.environ, variaveis, clear=True):
        with patch("src.config.load_dotenv"):
            with pytest.raises(ValueError, match= "entre 0 e 2"):
                carregar_configuracao()

def test_configuracao_limite_tokens_invalido():
    variaveis = {"GEMINI_API_KEY": "chave-ficticia", "GEMINI_MAX_OUTPUT_TOKENS": "abc"}

    with patch.dict(os.environ, variaveis, clear=True):
        with patch("src.config.load_dotenv"):
            with pytest.raises(ValueError, match="limite de tokens"):
                carregar_configuracao()

def test_configuracao_limite_tokens_nao_positivo():
    variaveis = {"GEMINI_API_KEY": "chave-ficticia", "GEMINI_MAX_OUTPUT_TOKENS": "0"}

    with patch.dict(os.environ, variaveis, clear=True):
        with patch("src.config.load_dotenv"):
            with pytest.raises(ValueError, match= "maior que zero"):
                carregar_configuracao()
