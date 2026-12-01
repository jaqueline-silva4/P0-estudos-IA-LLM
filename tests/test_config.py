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
    with patch.dict(os.environ, {"GEMINI_API_KEY": "chave-ficticia"}):
        with patch("src.config.load_dotenv"):
            with patch("src.config.genai.Client") as cliente:
                carregar_configuracao()

                cliente.assert_called_once_with(api_key="chave-ficticia")