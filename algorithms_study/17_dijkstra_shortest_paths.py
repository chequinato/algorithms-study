"""17_dijkstra_shortest_paths.py

Dijkstra encontra a menor distancia de um ponto inicial ate os outros pontos.
Ele funciona em grafos com pesos positivos.
"""


def dijkstra(grafo, inicio):
    distancias = {no: float("inf") for no in grafo}
    distancias[inicio] = 0
    visitados = set()

    while len(visitados) < len(grafo):
        no_atual = None

        for no in grafo:
            if no not in visitados:
                if no_atual is None or distancias[no] < distancias[no_atual]:
                    no_atual = no

        visitados.add(no_atual)

        for vizinho, peso in grafo[no_atual]:
            nova_distancia = distancias[no_atual] + peso

            if nova_distancia < distancias[vizinho]:
                distancias[vizinho] = nova_distancia

    return distancias


if __name__ == "__main__":
    grafo = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }

    resultado = dijkstra(grafo, "A")

    for no, distancia in resultado.items():
        print(f"Distancia de A ate {no}: {distancia}")

