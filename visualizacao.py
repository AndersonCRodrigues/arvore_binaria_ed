import networkx as nx
import matplotlib.pyplot as plt


def adicionar_arestas(grafo, no, pos, x=0, y=0, largura=2):
    if no is not None:
        grafo.add_node(no.valor, pos=(x, y))

        if no.esquerda is not None:
            grafo.add_edge(no.valor, no.esquerda.valor)
            adicionar_arestas(grafo, no.esquerda, pos, x - largura, y - 1, largura / 2)

        if no.direita is not None:
            grafo.add_edge(no.valor, no.direita.valor)
            adicionar_arestas(grafo, no.direita, pos, x + largura, y - 1, largura / 2)


def plotar_arvore(arvore):
    if arvore.raiz is None:
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.text(0.5, 0.5, "Árvore Vazia", ha="center", va="center", fontsize=20)
        ax.axis("off")
        return fig

    grafo = nx.DiGraph()
    pos = {}
    adicionar_arestas(grafo, arvore.raiz, pos)

    fig, ax = plt.subplots(figsize=(12, 8))
    pos = nx.get_node_attributes(grafo, "pos")

    nx.draw(
        grafo,
        pos,
        ax=ax,
        with_labels=True,
        node_size=800,
        node_color="lightblue",
        font_size=12,
        font_weight="bold",
        arrows=True,
        edge_color="gray",
        arrowsize=20,
    )

    ax.set_title("Árvore Binária de Busca", fontsize=16, fontweight="bold")
    plt.tight_layout()

    return fig
