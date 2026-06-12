"""15_merge_sort.py

Merge Sort divide a lista em duas partes, ordena cada parte e depois junta
tudo em ordem.

Complexidade: O(n log n)
"""


def merge_sort(lista):
    if len(lista) <= 1:
        return lista

    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])

    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        if esquerda[i] < direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado += esquerda[i:]
    resultado += direita[j:]

    return resultado


if __name__ == "__main__":
    numeros = [5, 2, 8, 1, 3, 7, 6, 4]
    print("Original:", numeros)
    print("Ordenado:", merge_sort(numeros))

