import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

def carregar_configuracao():
    """Carrega e valida as configurações necessárias para o Gemini"""

    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Chave GEMINI_API_KEY não encontrada."
                         "Verifique o arquivo .env.")

    modelo = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    try:
        temperatura = float(
            os.getenv("GEMINI_TEMPERATURE", "0.2")
        )

        limite_tokens = int(
            os.getenv("GEMINI_MAX_OUTPUT_TOKENS", "256")
        )

    except ValueError as erro:
        raise ValueError("Verifique os valores de temperatura e limite de tokens.") from erro

    if not 0 <= temperatura <= 2:
        raise ValueError("A temperatura deve estar entre 0 e 2.")

    if limite_tokens <= 0:
        raise ValueError("Limite de tokens deve ser maior que zero.")

    cliente = genai.Client(api_key=api_key)

    configuracao_geracao = types.GenerateContentConfig(
        temperature=temperatura,
        max_output_tokens=limite_tokens
    )

    return cliente, modelo, configuracao_geracao