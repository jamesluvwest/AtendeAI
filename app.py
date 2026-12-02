
import streamlit as st

# Importa a lógica principal do agente
from agent.assistant import gerar_resposta

# Importa as funções do banco de dados
from database.connection import (
    criar_tabela,
    salvar_mensagem,
    carregar_mensagens,
    limpar_mensagens
)


# Configuração da página
st.set_page_config(
    page_title="AtendeAI",
    page_icon="🤖",
    layout="centered"
)


# Identificação do agente
st.title("🤖 AtendeAI")
st.subheader("Agente Inteligente de Atendimento Humanizado")

st.write(
    "Olá! Sou o AtendeAI. Estou aqui para ajudar "
    "você de forma clara, cordial e humanizada."
)


# Garante que a tabela exista
criar_tabela()


# Carrega o histórico salvo no SQLite
if "messages" not in st.session_state:
    st.session_state.messages = carregar_mensagens()


# Exibe o histórico da conversa
for item in st.session_state.messages:

    with st.chat_message(item["role"]):
        st.write(item["content"])


# Recebe mensagem do usuário
mensagem_usuario = st.chat_input("Digite sua mensagem...")


if mensagem_usuario:

    # Salva a mensagem do usuário no banco SQLite
    salvar_mensagem("user", mensagem_usuario)

    # Atualiza o histórico da sessão
    st.session_state.messages.append({
        "role": "user",
        "content": mensagem_usuario
    })

    # Gera resposta utilizando o módulo assistant.py
    resposta = gerar_resposta(
        mensagem_usuario,
        st.session_state.messages
    )

    # Salva a resposta do agente no banco SQLite
    salvar_mensagem("assistant", resposta)

    # Atualiza o histórico da sessão
    st.session_state.messages.append({
        "role": "assistant",
        "content": resposta
    })

    # Atualiza a interface
    st.rerun()


# Botão para limpar a conversa
if st.button("Limpar conversa"):

    limpar_mensagens()
    st.session_state.messages = []

    st.rerun()
