import os

import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


MODEL = "gpt-5.4-mini"

EMPRESAS = [
    "ACME Corp",
    "Globex Corporation",
    "Soylent Corp",
    "Initech",
    "Umbrella Corporation",
]
TRIMESTRES = ["Q1", "Q2", "Q3", "Q4"]
ANOS = [2021, 2022, 2023, 2024]
IDIOMAS = ["Português", "Inglês", "Espanhol", "Francês", "Alemão"]
ANALISES = [
    "Análise do Balanço Patrimonial",
    "Análise do Fluxo de Caixa",
    "Análise de Tendências",
    "Análise de Receita e Lucro",
    "Análise de Posição de Mercado",
]


@st.cache_resource
def criar_chain(api_key: str):
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Você é um analista financeiro cuidadoso. Não invente números, "
                "resultados ou fatos sobre empresas. Se os dados fornecidos forem "
                "insuficientes, declare as limitações e ofereça uma análise "
                "qualitativa, deixando claro o que precisa ser confirmado.",
            ),
            (
                "human",
                """Escreva um relatório financeiro para a empresa {empresa},
no período {periodo}. Redija em {idioma} e analise: {analise}.

Dados fornecidos pelo usuário:
{dados}

Apresente insights, conclusões e limitações dos dados. Formate em Markdown.""",
            ),
        ]
    )
    modelo = ChatOpenAI(model=MODEL, api_key=api_key, temperature=0.2)
    return prompt | modelo | StrOutputParser()


load_dotenv()

st.set_page_config(page_title="Relatório financeiro", page_icon="📊")
st.title("Gerador de relatório financeiro")
st.write(
    "Selecione o escopo do relatório. Para uma análise baseada em fatos, "
    "inclua os dados financeiros disponíveis."
)

with st.sidebar:
    st.header("Configuração")
    with st.form("configuracao_relatorio"):
        empresa = st.selectbox("Empresa", EMPRESAS)
        trimestre = st.selectbox("Trimestre", TRIMESTRES)
        ano = st.selectbox("Ano", ANOS, index=len(ANOS) - 1)
        idioma = st.selectbox("Idioma", IDIOMAS)
        analise = st.selectbox("Tipo de análise", ANALISES)
        dados = st.text_area(
            "Dados financeiros (opcional)",
            placeholder="Cole aqui métricas ou informações relevantes.",
        )
        gerar = st.form_submit_button("Gerar relatório", type="primary")

if gerar:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        st.error(
            "OPENAI_API_KEY não encontrada. Configure a chave no arquivo .env "
            "e reinicie o app."
        )
        st.stop()

    chain = criar_chain(api_key)
    with st.spinner("Gerando relatório..."):
        relatorio = chain.invoke(
            {
                "empresa": empresa,
                "periodo": f"{trimestre} {ano}",
                "idioma": idioma,
                "analise": analise,
                "dados": dados.strip() or "Nenhum dado financeiro foi fornecido.",
            }
        )

    st.subheader("Relatório gerado")
    st.markdown(relatorio)
