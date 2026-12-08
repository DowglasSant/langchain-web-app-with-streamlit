# Gerador de relatório financeiro

Aplicação de estudo que combina Streamlit com LangChain para gerar um relatório
financeiro em Markdown usando um modelo da OpenAI. O exemplo é didático: sem
dados fornecidos, o modelo deve explicitar as limitações em vez de inventar
números ou fatos sobre a empresa.

## O que é Streamlit?

Streamlit é um framework Python para criar aplicações web interativas,
especialmente útil para protótipos, ferramentas internas e demonstrações de
ciência de dados e IA. Não é necessário escrever HTML, CSS ou JavaScript para
montar interfaces comuns: chamadas Python como `st.selectbox`, `st.text_area`
e `st.button` viram componentes interativos.

Entre as facilidades usadas aqui:

- **Reexecução automática:** ao interagir com os controles, o script roda
  novamente e atualiza a interface.
- **Widgets e sidebar:** formulários, seletores e campos de texto ajudam a
  coletar parâmetros sem criar uma API ou frontend separado.
- **Feedback integrado:** `st.spinner`, `st.error` e `st.markdown` mostram
  progresso, problemas e conteúdo formatado.
- **Cache de recursos:** `st.cache_resource` reaproveita a cadeia LangChain
  durante a sessão do processo, evitando recriá-la em cada interação.

## Conceitos de LangChain neste exemplo

- **`ChatPromptTemplate`:** separa as instruções da tarefa dos valores
  preenchidos pela interface.
- **LCEL (`|`):** conecta prompt, modelo e parser em uma cadeia legível.
- **`ChatOpenAI`:** integra um modelo de chat da OpenAI.
- **`StrOutputParser`:** converte a resposta do modelo para texto simples,
  pronto para renderização como Markdown.

O fluxo é: widgets do Streamlit → template de prompt → modelo → parser →
relatório. Em aplicações reais, valide as fontes, datas e unidades dos dados
financeiros, trate erros de API conforme a experiência desejada e revise as
respostas antes de usá-las para decisões.

## Configuração e execução

Requer Python 3.10 ou superior.

1. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

3. Crie o arquivo local `.env` com a variável `OPENAI_API_KEY`. Use
   `.env-example` como referência. O `.env` está ignorado pelo Git e não deve
   ser compartilhado.

4. Inicie o app:

   ```bash
   streamlit run app.py --server.port 8504
   ```

O modelo configurado está em `app.py` (`gpt-5.4-mini`). O uso requer uma chave
válida e pode gerar custos na conta da OpenAI.
