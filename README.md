# 🤖 AtendeAI — Agente Inteligente de Atendimento Humanizado

Assistente virtual desenvolvido em Python com Streamlit e integrado à API do Google Gemini para atendimento humanizado, contextual e com memória interna.

## 🚀 Demonstração Online (Teste agora sem instalar nada)
Acesse o aplicativo rodando diretamente na nuvem:
👉 **[Abrir AtendeAI no Streamlit Cloud](https://streamlit.app)**

---

## 🛠️ Como rodar o projeto localmente (para desenvolvedores e recrutadores)

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd AtendeAI
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure sua chave da API Gemini:**
   * Gere uma chave gratuita no [Google AI Studio](https://google.com).
   * Renomeie o arquivo `.env.example` para `.env` e cole sua chave:
     ```env
     GEMINI_API_KEY="sua_chave_aqui"
     ```

4. **Execute a aplicação:**
   ```bash
   streamlit run app.py
   ```

---

## 🔒 Privacidade e Conformidade com a LGPD

Este projeto foi estruturado seguindo boas práticas alinhadas à **Lei Geral de Proteção de Dados (Lei nº 13.709/2018)**:

* **Minimização e Retenção Temporária de Dados:** Na versão hospedada em nuvem, o histórico de conversas é mantido apenas de forma efêmera durante a sessão ativa, sendo descartado ao reiniciar a aplicação ou clicar no botão **"Limpar conversa"**.
* **Proteção de Credenciais e Repositório:** Chaves de API são isoladas via `st.secrets` e `.env` (bloqueados pelo `.gitignore`), e nenhum banco de dados com registros de conversas reais é versionado publicamente no GitHub.
* **Transparência e Uso Responsável:** Por ser um ambiente público de demonstração, recomenda-se não inserir dados pessoais sensíveis (como CPF, senhas, endereços residenciais ou informações financeiras) durante os testes.
