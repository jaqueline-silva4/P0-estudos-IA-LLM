import os

from dotenv import load_dotenv
from google import genai

def carregar_configuracao():
    """Carrega e valida as configurações necessárias para o Gemini"""

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Chave GEMINI_API_KEY não encontrada."
                         "Verifique o arquivo .env.")

    return genai.Client(api_key=api_key)