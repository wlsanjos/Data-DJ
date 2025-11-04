# 🎶 Data DJ

Imagine poder conversar com seu banco de dados como se fosse um amigo que entende tudo sobre os seus dados. É exatamente isso que o **Data DJ** faz!

Ele é um assistente inteligente que usa inteligência artificial para transformar suas perguntas em português (tipo "Quais são os 5 artistas com mais músicas?") em consultas SQL complexas, executar tudo automaticamente e te responder de forma super clara e amigável.

Sem precisar saber SQL, sem precisar decorar nomes de tabelas. Você só pergunta, e o DJ cuida do resto! 🎧

## 🚀 Veja Ele em Ação

Aqui está o Data DJ respondendo uma pergunta bem complexa que exige que ele explore as tabelas, faça conexões entre elas e te dê uma resposta completa.

![Demonstração 1 - Interface do Data DJ](https://i.imgur.com/QkDepKx.png)

![Demonstração 2 - Resposta do Data DJ](https://i.imgur.com/4lGVC8S.png)

## 🎯 Por Que Esse Projeto Existe?

Esse projeto foi criado para mostrar como é possível construir **Agentes de IA** que realmente fazem coisas úteis, não só conversam. O Data DJ é mais do que um chatbot - ele é um assistente que:

1.  **Entende** o que você quer saber (mesmo que você não saiba exatamente como perguntar)
2.  **Explora** o banco de dados sozinho para descobrir o que tem disponível
3.  **Pensa** na melhor forma de buscar essa informação
4.  **Executa** a busca e te traz a resposta de forma clara

É basicamente ter um analista de dados que trabalha 24/7 e nunca fica cansado! 😄

## 🛠️ O Que Usamos Aqui?

- **Python 3.11+** - A linguagem que faz tudo acontecer
- **LangChain** - O framework que conecta tudo e cria a "inteligência" do agente
- **Google Gemini** - O cérebro que entende português e gera SQL (via `langchain-google-genai`)
- **Streamlit** - Para criar uma interface bonita e fácil de usar rapidamente
- **SQLAlchemy & SQLite** - Para conversar com o banco de dados
- **Banco Chinook** - Um banco de dados de exemplo super legal que simula uma loja de música digital (é tipo o "Hello World" dos bancos de dados SQL)

## ⚙️ Como Colocar pra Rodar

É mais fácil do que parece! Só seguir os passinhos abaixo:

### 1. O Que Você Precisa Antes

- **Python 3.11 ou mais novo** instalado na sua máquina ([baixe aqui se precisar](https://www.python.org/downloads/))
- Uma **chave de API do Google** (é grátis! [Pega aqui no Google AI Studio](https://aistudio.google.com/app/apikey))

### 2. Montando o Ambiente

1.  **Primeiro, baixe o projeto:**

    ```bash
    git clone https://github.com/wlsanjos/Data-DJ
    cd Data-DJ
    ```

2.  **Crie um ambiente virtual** (isso evita que as dependências baguncem outras coisas no seu computador):

    ```bash
    # No Mac/Linux
    python3 -m venv venv
    source venv/bin/activate

    # No Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

    Quando der certo, você vai ver `(venv)` no começo da linha do terminal. Isso significa que está funcionando! ✨

3.  **Instale tudo que precisa:**

    ```bash
    pip install -r requirements.txt
    ```

    Isso vai instalar todas as bibliotecas necessárias. Pode levar alguns minutinhos na primeira vez.

4.  **Configure sua API Key:**

    - Crie um arquivo chamado `.env` na pasta raiz do projeto (sim, só o nome `.env`, sem extensão)
    - Abra ele e coloque sua chave assim:

    ```
    GOOGLE_API_KEY="cole_sua_chave_aqui"
    ```

    **Dica:** Não compartilhe esse arquivo! Ele tem informações sensíveis. Por isso ele já está no `.gitignore`.

### 3. Hora de Rodar!

Agora é só executar e se divertir:

```bash
streamlit run src/app.py
```

O Streamlit vai abrir automaticamente no seu navegador (geralmente em `http://localhost:8501`). Pronto! Agora é só começar a fazer perguntas para o Data DJ! 🎉

**Dica:** Se quiser ver como o agente está "pensando" (as queries SQL que ele gera), olhe o terminal onde você rodou o comando. Lá você vai ver todo o processo de raciocínio dele em tempo real!
