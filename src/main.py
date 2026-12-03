import logging

from src.config import carregar_configuracao
from src.classifier import classificar_solicitacao

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

def main():
    """Executa a aplicação de classificação de solicitações."""

    logger.info("Aplicação iniciada.")

    solicitacao = input("Digite sua solicitação: ").strip()

    if not solicitacao:
        logger.warning("Solicitação vazia recebida.")
        print("\nErro: a solicitação não pode ser vazia.")
        return

    logger.info("Solicitação recebida para classificação.")

    try:
        cliente, modelo, configuracao_geracao = carregar_configuracao()

        resultado = classificar_solicitacao(cliente, modelo, configuracao_geracao, solicitacao)

        logger.info("Classificação concluída com sucesso.")
        print("\nResultado da classificação:")
        print(resultado)

    except ValueError as erro:
        logger.warning("Falha na classificação: erro de validação.")
        print(f"\nErro: {erro}")

    except Exception:
        logger.error("Ocorreu um erro inesperado na aplicação.")
        print("\nOcorreu um erro inesperado ao processar sua solicitação. "
            "Tente novamente mais tarde."
        )

if __name__ == "__main__":
    main()



