"""16_quick_sort.py

Quick Sort escolhe um pivo, separa os menores e maiores, e ordena cada lado.

Complexidade media: O(n log n)
Pior caso: O(n^2)
"""


def quick_sort(lista):
    if len(lista) <= 1:
        return lista

    pivo = lista[0]
    menores = []
    iguais = []
    maiores = []

    for numero in lista:
        if numero < pivo:
            menores.append(numero)
        elif numero > pivo:
            maiores.append(numero)
        else:
            iguais.append(numero)

    return quick_sort(menores) + iguais + quick_sort(maiores)


if __name__ == "__main__":
    numeros = [5, 2, 8, 1, 3, 7, 6, 4]
    print("Original:", numeros)
    print("Ordenado:", quick_sort(numeros))

