
import sqlite3
from pathlib import Path

# Localiza a pasta principal do projeto
PASTA_PROJETO = Path(__file__).resolve().parent.parent

# Caminho do banco de dados
CAMINHO_BANCO = PASTA_PROJETO / "atendeai.db"


# Cria conexão com o banco
def conectar():

    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row

    return conexao


# Cria a tabela
def criar_tabela():

    conexao = conectar()

    try:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS mensagens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                papel TEXT NOT NULL,
                conteudo TEXT NOT NULL,
                data_hora TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conexao.commit()

    finally:
        conexao.close()


# Salva mensagens
def salvar_mensagem(papel, conteudo):

    conexao = conectar()

    try:
        conexao.execute(
            "INSERT INTO mensagens (papel, conteudo) VALUES (?, ?)",
            (papel, conteudo)
        )
        conexao.commit()

    finally:
        conexao.close()


# Recupera mensagens
def carregar_mensagens():

    conexao = conectar()

    try:
        cursor = conexao.execute(
            "SELECT papel, conteudo FROM mensagens ORDER BY id ASC"
        )

        linhas = cursor.fetchall()

        return [
            {
                "role": linha["papel"],
                "content": linha["conteudo"]
            }
            for linha in linhas
        ]

    finally:
        conexao.close()


# Limpa o histórico
def limpar_mensagens():

    conexao = conectar()

    try:
        conexao.execute("DELETE FROM mensagens")
        conexao.commit()

    finally:
        conexao.close()
