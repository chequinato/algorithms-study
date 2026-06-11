# Arquivo destinado a estudos sobre algoritmos e estruturas de dados

# Exercício 1 - encontrar o maior número em uma lista

nums = [5, 8, 2, 10, 1]

def encontrar_maior(nums):
    if not nums:
        return None  # Retorna None se a lista estiver vazia
    
    maior = nums[0]

    for num in nums:
        if num > maior:
            maior = num
    return maior

maior_numero = encontrar_maior(nums)
print(f"O maior número é: {maior_numero}")

# Exercício 2 - Encontrar o menor número em uma lista

nums2 = [5, 8, 2, 10, 1]

def encontrar_menor(nums2):
    if not nums2:
        return None  # Retorna None se a lista estiver vazia
    
    menor = nums2[0]

    for num in nums2:
        if num < menor:
            menor = num
    return menor

menor_numero = encontrar_menor(nums2)
print(f"O menor número é: {menor_numero}")

# Exercício 3 - Contar os números pares em uma lista

lista_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

contador_pares = 0

def encontrar_pares(lista_numeros):
    contador_pares = 0
    for numero in lista_numeros:
        if numero % 2 == 0:
            contador_pares += 1
    return contador_pares
    
contador_pares = encontrar_pares(lista_numeros)
print(f"A quantidade de números pares é: {contador_pares}")

# Exercício 4 - Insertion Sort

insertion_array = [5, 8, 2, 10, 1, 3, 7, 6, 4, 9]

def insertion_sort (insertion_array):
    for i in range (1, len(insertion_array)):
        atual = insertion_array[i]
        j = i - 1

        while j >= 0 and insertion_array[j] > atual:
            insertion_array[j + 1] = insertion_array[j]
            j -= 1
        insertion_array[j + 1] = atual
insertion_sort(insertion_array)
print(f"Array ordenado: {insertion_array}")

# Exercício 5 - Bubble Sort

bubble_array = [5, 8, 2, 10, 1, 3, 7, 6, 4, 9]
def bubble_sort(bubble_array):
    n = len(bubble_array)
    for i in range (n):
        for j in range (0, n - 1):
            if bubble_array[j] > bubble_array[j + 1]:
                bubble_array[j], bubble_array[j + 1] = bubble_array[j + 1], bubble_array[j]
bubble_sort(bubble_array)
print(f"Array ordenado: {bubble_array}")

# Exercício 6 - Palíndromo
palindrome = "arara"

def is_palindrome(palindrome):
    left = 0
    right = len(palindrome) - 1

    while left < right:
        if palindrome[left] != palindrome[right]:
            return False
        
        left += 1
        right -= 1
    return True

if is_palindrome(palindrome):
    print(f"{palindrome} é um palíndromo.")

# Exercício 7 - Binary Search

binary_search_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

alvo = 7

def binary_search (binary_search_array, alvo):
    left = 0
    right = len(binary_search_array) - 1

    while left <= right:
        test = (left + right) // 2
        if binary_search_array[test] == alvo:
            return test
        
        elif binary_search_array[test] < alvo:
            left = test + 1
            return left
        else:
            right = test - 1
            return right

    return -1  # Retorna -1 se o alvo não for encontrado

resultado = binary_search(binary_search_array, alvo)
if resultado != -1:
    print(f"O número {alvo} foi encontrado no índice {resultado}.")
else:
    print(f"O número {alvo} não foi encontrado.")


# Exercício 8 - Two Sum

two_sum_array = [2, 7, 11, 15]
alvo = 9

def two_sum(two_sum_array, alvo):
    for i in range(len(two_sum_array)):
        for j in range(i + 1, len(two_sum_array)):
            if two_sum_array[i] + two_sum_array[j] == alvo:
                return [i, j]
resultado = two_sum(two_sum_array, alvo)
if resultado:
    print(f"Os índices dos números que somam {alvo} são: {resultado}.")
else:
    print(f"Não foram encontrados números que somam {alvo}.")

# Exercício 9 - Two Sum com Hashmap

two_sum_array2 = [2, 7, 11, 15]
alvo2 = 9

def two_sum_hashmap(two_sum_array2, alvo2):
    hashmap = {}
    for i, num in enumerate (two_sum_array2):
        calculo = alvo2 - num
        if calculo in hashmap:
            return hashmap[calculo], i
        hashmap[num] = i
        
resultado2 = two_sum_hashmap(two_sum_array2, alvo2)
if resultado2:
    print(f"Os números que somam {alvo2} são: {resultado2}.")
else:   
    print(f"Não foram encontrados números que somam {alvo2}.")


# Exercício 10 - Fibonacci - Elaborado

def fibonacci(n):

    a = 0
    b = 1
    
    for _ in range(n):
        a, b = b, a + b

    return a

print(fibonacci(100))

# Exercício 11 - Fibonacci - Simples

def fibonacci2(n):

    if n <= 1:
        return n
    
    return fibonacci2(n-1) + fibonacci2(n-2)

print(fibonacci2(50)) # Versão fica lenta ao crescer

# Exercício 12 - Árvore Binária DFS
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
def dfs(node):
    if node is None:
        return
    
    print(node.value)  # Processa o nó atual
    dfs(node.left)    # Visita a subárvore esquerda
    dfs(node.right)   # Visita a subárvore direita

# Criando uma árvore binária de exemplo
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print("DFS Traversal:")
dfs(root) 

# Exercício 13 - Árvore Binária DFS 2
def dfs(graph, node, visited=None):

    if visited is None:
        visited.set()

    visited.add(node)

    print(node)

    for neighbor in graph[node]:
        if neighbor is not visited:
            dfs(graph, neighbor, visited)

# Exercício 14 - Árvore Binária BFS

from collection import deque

def bfs (graph, start):
    visited = set()

    queue = deque([start])

    visited.add(start)

    while queue:

        node = queue.popleft()
        print(node)

        for neighbor in graph[node]:
            if neighbor is not visited:
                visited.add(neighbor)
                queue.append(neighbor)
