# Módulo responsável pela comunicação com a API Google Gemini

import os
import streamlit as st
from dotenv import load_dotenv
from google import genai


# Carrega as variáveis do arquivo .env (para uso local)
load_dotenv()

# Recupera a chave de API (tenta primeiro os Secrets do Streamlit Cloud, depois o .env)
API_KEY = None
try:
    if "GEMINI_API_KEY" in st.secrets:
        API_KEY = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

if not API_KEY:
    API_KEY = os.getenv("GEMINI_API_KEY")


# Verifica se a chave foi configurada
if not API_KEY:
    raise ValueError(
        "A chave GEMINI_API_KEY não foi encontrada nos Secrets ou no arquivo .env."
    )


# Cria o cliente de conexão com o Gemini
cliente = genai.Client(api_key=API_KEY)


def consultar_gemini(prompt, historico):
    """
    Envia uma solicitação ao Gemini e retorna a resposta.

    prompt: instruções de comportamento do AtendeAI.
    historico: mensagens anteriores da conversa.
    """

    # Organiza o histórico em texto
    contexto = ""

    for mensagem in historico:
        papel = mensagem["role"]
        conteudo = mensagem["content"]

        contexto += f"{papel}: {conteudo}\n"

    # Monta a solicitação
    conteudo_final = (
        f"{prompt}\n\n"
        f"HISTÓRICO DA CONVERSA:\n{contexto}\n"
        "Responda à última mensagem do usuário de forma humanizada."
    )

    # Envia a solicitação ao modelo Gemini atualizado
    resposta = cliente.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=conteudo_final
    )

    return resposta.text
