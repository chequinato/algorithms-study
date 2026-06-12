"""19_dfs_iterative.py

DFS iterativo percorre o grafo usando uma pilha.
"""


def dfs_iterative(grafo, inicio):
    visitados = set()
    ordem = []
    pilha = [inicio]

    while pilha:
        no = pilha.pop()

        if no not in visitados:
            visitados.add(no)
            ordem.append(no)

            for vizinho in reversed(grafo[no]):
                pilha.append(vizinho)

    return ordem


if __name__ == "__main__":
    grafo = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["E"],
        "D": [],
        "E": [],
    }

    print("Ordem DFS:", dfs_iterative(grafo, "A"))

