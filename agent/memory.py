
# Módulo responsável pela memória contextual do AtendeAI


def identificar_nome(historico):
    """
    Procura o nome informado pelo usuário no histórico.
    """

    for mensagem in historico:

        if mensagem["role"] == "user":

            texto = mensagem["content"].strip()
            texto_minusculo = texto.lower()

            if texto_minusculo.startswith("meu nome é "):
                return texto[11:].strip().rstrip(".")

            if texto_minusculo.startswith("meu nome e "):
                return texto[11:].strip().rstrip(".")

    return None


def recuperar_informacoes(historico):
    """
    Recupera informações relevantes fornecidas pelo usuário.
    """

    informacoes = []

    nome = identificar_nome(historico)

    if nome:
        informacoes.append(f"seu nome é {nome}")

    dificuldade_acesso = False

    for mensagem in historico:

        if mensagem["role"] == "user":

            texto = mensagem["content"].lower()

            if (
                "dificuldade" in texto
                and ("acessar" in texto or "acesso" in texto)
            ) or "não consigo acessar" in texto:

                dificuldade_acesso = True

    if dificuldade_acesso:
        informacoes.append(
            "você está com dificuldades para acessar sua conta"
        )

    return informacoes
