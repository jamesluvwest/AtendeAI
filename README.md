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
