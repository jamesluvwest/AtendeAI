# Lógica principal do agente AtendeAI

from agent.memory import identificar_nome, recuperar_informacoes
from agent.gemini_client import consultar_gemini

# Tenta carregar o prompt personalizado, se existir
try:
    from agent.prompt import SYSTEM_PROMPT
except ImportError:
    SYSTEM_PROMPT = (
        "Você é o AtendeAI, um assistente virtual de atendimento humanizado. "
        "Responda de forma clara, cordial, objetiva e prestativa em português."
    )


def gerar_resposta(mensagem_usuario, historico):
    # Recupera informações salvas no histórico
    nome = identificar_nome(historico)
    informacoes = recuperar_informacoes(historico)

    # Monta instruções com o contexto da memória do usuário
    instrucoes = SYSTEM_PROMPT
    if nome:
        instrucoes += f"\nO nome do usuário é {nome}. Trate-o pelo nome de forma cordial."
    if informacoes:
        instrucoes += f"\nInformações já fornecidas pelo usuário: {', '.join(informacoes)}."

    # Adiciona a mensagem atual ao histórico para envio ao Gemini
    historico_completo = historico + [{"role": "user", "content": mensagem_usuario}]

    try:
        return consultar_gemini(instrucoes, historico_completo)
    except Exception as erro:
        return f"Desculpe, tive um problema técnico ao consultar a IA: {erro}"

