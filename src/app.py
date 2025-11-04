import streamlit as st
import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.agent_toolkits import create_sql_agent

load_dotenv()

if "GOOGLE_API_KEY" not in os.environ:
    st.error("ERRO: GOOGLE_API_KEY não encontrada.")
    st.info("Por favor, crie um arquivo .env e adicione sua GOOGLE_API_KEY.")
    st.stop()

DB_FILE = "Chinook_Sqlite.sqlite"

if not os.path.exists(DB_FILE):
    st.error(f"ERRO: Arquivo do banco de dados '{DB_FILE}' não encontrado.")
    st.info(f"Por favor, baixe o arquivo 'Chinook_Sqlite.sqlite' e coloque-o na mesma pasta do app.py.")
    st.stop()


# Conecta ao banco de dados SQLite usando SQLAlchemy
# O LangChain usará esta conexão para "olhar" as tabelas e executar as queries
try:
    db_uri = f"sqlite:///{DB_FILE}"
    db = SQLDatabase.from_uri(db_uri)
except Exception as e:
    st.error(f"Erro ao conectar com o banco de dados: {e}")
    st.stop()


# Inicializa o LLM (Gemini)
llm = ChatGoogleGenerativeAI(
    model="gemini-pro-latest",
    temperature=0
)

# Cria o Agente SQL
# Este comando "mágico" do LangChain:
# 1. Dá ao LLM acesso ao "schema" do banco de dados (nomes de tabelas e colunas).
# 2. Dá ao LLM uma ferramenta para "executar" queries SQL.
# 3. 'verbose=True' faz o agente "pensar em voz alta" no console (ótimo para debug!)
try:
    agent_executor = create_sql_agent(
        llm=llm,
        db=db,
        agent_type="openai-tools",
        verbose=True
    )
except Exception as e:
    st.error(f"Erro ao criar o agente SQL: {e}")
    st.stop()


st.set_page_config(page_title="Data DJ", page_icon="🎶")
st.title("🎶 Data DJ")
st.write("Converse com seus dados! Faça uma pergunta em português sobre o banco de dados 'Chinook'.")

st.info(
    "**Exemplos de perguntas:**\n"
    "- 'Quais são os 5 artistas com mais músicas?'\n"
    "- 'Liste os 10 clientes que mais compraram (em valor total) no Brasil.'\n"
    "- 'Qual o gênero musical mais popular nos EUA?'\n"
    "- 'Mostre o nome completo e o email dos clientes de Portugal.'\n"
    "- 'Quanto a loja faturou no total?'"
)

user_question = st.text_input("Sua pergunta:", key="user_question")

if user_question:
    prompt_final = f"""
    Baseado no banco de dados, responda à seguinte pergunta:
    {user_question}

    Responda em português do Brasil.
    """

    with st.spinner("O DJ está compondo sua resposta... 🎶"):
        try:
            response = agent_executor.invoke({"input": prompt_final})
            st.success("### Resposta:")
            st.markdown(response["output"])
            #st.markdown(response["output"]["text"])

            with st.expander("Ver processo de pensamento do Agente (saída do console)"):
                st.info("Para ver o processo de pensamento do agente (incluindo o SQL gerado), "
                        "olhe o console (terminal) onde você executou o Streamlit. "
                        "Isso é possível graças ao 'verbose=True'.")

        except Exception as e:
            st.error(f"Ocorreu um erro ao processar sua pergunta: {e}")
