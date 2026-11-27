MODELO = "gemini-3.5-flash-lite"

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

def classificar_solicitacao(cliente,solicitacao):
    """Envia uma solicitação para o Gemini e retorna sua classificação."""

    if not solicitacao or not solicitacao.strip():
        raise ValueError("A solicitação não pode estar vazia.")

    prompt = preparar_prompt(solicitacao)

    resposta = cliente.models.generate_content(
        model = MODELO, contents = prompt
    )

    if not resposta or not resposta.text or not resposta.text.strip():
        raise ValueError("O Gemini retornou uma resposta vazia.")

    return resposta.text.strip()
