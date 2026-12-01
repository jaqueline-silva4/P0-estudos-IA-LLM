from src.config import carregar_configuracao
from src.classifier import classificar_solicitacao

def main():
    """Executa a aplicação de classificação de solicitações."""

    solicitacao = input("Digite sua solicitação: ").strip()

    if not solicitacao:
        print("\nErro: a solicitação não pode ser vazia.")
        return

    try:
        client = carregar_configuracao()

        resultado = classificar_solicitacao(client, solicitacao)

        print("\nResultado da classificação:")
        print(resultado)

    except ValueError as erro:
        print(f"\nErro: {erro}")

    except Exception:
        print("\nOcorreu um erro inesperado ao processar sua solicitação. "
            "Tente novamente mais tarde."
        )

if __name__ == "__main__":
    main()



