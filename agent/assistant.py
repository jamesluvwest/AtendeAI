
# Lógica principal do agente AtendeAI

# Importa as funções de memória
from agent.memory import identificar_nome, recuperar_informacoes


def gerar_resposta(mensagem_usuario, historico):

    pergunta = mensagem_usuario.lower()

    # Recupera informações do histórico
    nome = identificar_nome(historico)
    informacoes = recuperar_informacoes(historico)

    # Identifica perguntas sobre o nome
    if "nome" in pergunta and "qual" in pergunta:

        if nome:
            return f"Você informou que seu nome é {nome}."

        return "Você ainda não me informou seu nome."

    # Identifica perguntas sobre informações anteriores
    if (
        "qual informação" in pergunta
        or "qual informacao" in pergunta
        or "o que eu já informei" in pergunta
        or "o que eu ja informei" in pergunta
    ):

        if informacoes:
            return (
                "Até agora, você me informou que "
                + " e que ".join(informacoes)
                + "."
            )

        return "Ainda não identifiquei informações anteriores."

    # Identifica dificuldades de acesso
    if (
        "dificuldade" in pergunta
        or "não consigo acessar" in pergunta
        or "problema de acesso" in pergunta
    ):

        if nome:
            return (
                f"Entendi, {nome}. Vamos tentar resolver isso. "
                "Qual mensagem de erro aparece quando você tenta acessar sua conta?"
            )

        return (
            "Entendi. Qual mensagem de erro aparece quando "
            "você tenta acessar sua conta?"
        )

    # Resposta padrão personalizada
    if nome:
        return (
            f"Entendi, {nome}. Pode me explicar um pouco mais "
            "para que eu possa ajudar?"
        )

    return (
        "Entendi. Pode me explicar um pouco mais "
        "para que eu possa ajudar?"
    )
