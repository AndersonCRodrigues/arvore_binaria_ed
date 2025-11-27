import streamlit as st
from arvore import ArvoreBinaria
from visualizacao import plotar_arvore

st.set_page_config(page_title="Árvore Binária de Busca", layout="wide")

st.title("Árvore Binária de Busca")

if "arvore" not in st.session_state:
    st.session_state.arvore = None
    st.session_state.valores_iniciais = []

with st.sidebar:
    st.header("Configurações")

    entrada = st.text_area(
        "Digite os números (separados por vírgula ou espaço):",
        "15, 10, 20, 8, 12, 17, 25, 6, 9, 11, 14, 16, 19, 22, 27, 5, 7, 13, 18, 21, 23, 26, 28, 4, 24",
        height=100,
    )

    if st.button("Criar Árvore", type="primary"):
        try:
            numeros = [
                int(x.strip()) for x in entrada.replace(",", " ").split() if x.strip()
            ]

            if len(numeros) == 0:
                st.error("Por favor, insira pelo menos um número!")
            else:
                st.session_state.arvore = ArvoreBinaria()
                st.session_state.valores_iniciais = numeros

                for num in numeros:
                    st.session_state.arvore.inserir(num)

                st.success(f"Árvore criada com {len(numeros)} elementos!")
        except ValueError:
            st.error("Erro: Digite apenas números válidos!")


if st.session_state.arvore is not None:
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Visualização da Árvore")
        fig = plotar_arvore(st.session_state.arvore)
        st.pyplot(fig)

    with col2:
        st.subheader("Operações")

        operacao = st.radio(
            "Escolha uma operação:", ["Buscar", "Inserir", "Remover"], horizontal=True
        )

        valor = st.number_input(
            "Valor:", min_value=-1000, max_value=1000, value=0, step=1
        )

        if st.button(f"Executar {operacao}", type="primary"):
            if operacao == "Buscar":
                if st.session_state.arvore.buscar(valor):
                    elementos = st.session_state.arvore.em_ordem()
                    posicao = elementos.index(valor)
                    st.success(
                        f"Elemento {valor} encontrado na posição {posicao} (em ordem)!"
                    )
                else:
                    st.warning(f"Elemento {valor} não foi encontrado na árvore!")

            elif operacao == "Inserir":
                if st.session_state.arvore.buscar(valor):
                    st.warning(f"O elemento {valor} já existe na árvore!")
                else:
                    st.session_state.arvore.inserir(valor)

                    valores_atuais = st.session_state.arvore.em_ordem()
                    st.session_state.arvore.reconstruir_balanceada(valores_atuais)

                    st.success(f"Elemento {valor} inserido e árvore rebalanceada!")
                    st.rerun()

            elif operacao == "Remover":
                existe = st.session_state.arvore.buscar(valor)

                if existe:
                    st.session_state.arvore.remover(valor)

                    valores_atuais = st.session_state.arvore.em_ordem()
                    if valores_atuais:
                        st.session_state.arvore.reconstruir_balanceada(valores_atuais)

                    st.success(f"Elemento {valor} removido e árvore rebalanceada!")
                    st.rerun()
                else:
                    st.warning(f"Elemento {valor} não encontrado na árvore!")

        st.divider()
        st.subheader("Informações")
        elementos = st.session_state.arvore.em_ordem()
        st.write(f"**Total de elementos:** {len(elementos)}")


else:
    st.info("Use o menu lateral para criar uma árvore binária de busca!")

    st.markdown(
        """
    ### Como usar:

    1. **Criar Árvore**: Digite os números no menu lateral e clique em "Criar Árvore"
    2. **Buscar**: Procura um elemento na árvore usando busca binária
    3. **Inserir**: Adiciona um novo elemento à árvore
    4. **Remover**: Remove um elemento e rebalanceia a árvore automaticamente

    A árvore é automaticamente rebalanceada após cada remoção para manter a eficiência!
    """
    )
