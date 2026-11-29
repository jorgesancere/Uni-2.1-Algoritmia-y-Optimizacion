
import numpy as np


def color_permitido(A, v, c, colores):
    """True si ningún vecino ya coloreado del vértice v tiene el color c."""
    for u in range(v):
        if A[v][u] == 1 and colores[u] == c:
            return False
    return True


def clique_voraz(A):
    """Tamaño de una clique encontrada de forma voraz (se calcula una sola vez)."""
    n = len(A)
    mejor = 0
    for inicio in range(n):
        clique = [inicio]
        for v in range(n):
            if v != inicio:
                conectado_a_todos = True
                for u in clique:
                    if A[v][u] != 1:
                        conectado_a_todos = False
                if conectado_a_todos:
                    clique.append(v)
        if len(clique) > mejor:
            mejor = len(clique)
    return mejor


def calcular_cota_optimista(usados, lb_clique):
    """usados: colores usados hasta ahora, lb_clique: tamaño de la clique."""
    if usados > lb_clique:
        return usados
    return lb_clique


def calcular_cota_pesimista(A):
    """Voraz. Devuelve (nº de colores, vector de colores)."""
    n = len(A)
    colores = [-1] * n

    for v in range(n):
        prohibidos = []
        for u in range(n):
            if A[v][u] == 1 and colores[u] != -1:
                prohibidos.append(colores[u])
        c = 0
        while c in prohibidos:
            c = c + 1
        colores[v] = c

    return max(colores) + 1, colores


def backtracking(A, v, colores, usados, lb, best, usar_cota=True):
    best["iters"] += 1
    n = len(A)

    # Caso base: todos los vértices coloreados
    if v == n:
        if usados < best["cost"]:
            best["cost"] = usados
            best["solution"] = colores.copy()
        return

    # Poda por cota optimista
    if usar_cota:
        cota = calcular_cota_optimista(usados, lb)
        if cota >= best["cost"]:
            return

    for c in range(usados + 1):
        # Poda por factibilidad
        if not color_permitido(A, v, c, colores):
            continue
        colores[v] = c
        if c + 1 > usados:
            nuevos_usados = c + 1
        else:
            nuevos_usados = usados
        backtracking(A, v + 1, colores, nuevos_usados, lb, best, usar_cota)
        colores[v] = -1                        # deshacer


def coloreado_backtracking(A, usar_cota=True, usar_voraz=True, mostrar_llamadas=False):
    """Devuelve (nº de colores, vector de colores)."""
    n = len(A)
    if n == 0:
        return 0, []

    best = {"solution": None, "cost": np.inf, "iters": 0}

    if usar_voraz:
        coste, colores = calcular_cota_pesimista(A)
        best["cost"] = coste
        best["solution"] = colores

    lb = clique_voraz(A)
    backtracking(A, 0, [-1] * n, 0, lb, best, usar_cota)

    if mostrar_llamadas:
        print("Llamadas recursivas:", best["iters"])

    return best["cost"], best["solution"]


if __name__ == '__main__':
    camino = [[0, 0, 0, 1],
              [0, 0, 1, 0],
              [0, 1, 0, 1],
              [1, 0, 1, 0]]
    print(coloreado_backtracking(camino))        # (2, ...)  el voraz da 3

    triangulo = [[0, 1, 1],
                 [1, 0, 1],
                 [1, 1, 0]]
    print(coloreado_backtracking(triangulo))     # (3, [0, 1, 2])

    # Grafo de 9 vértices para comparar versiones
    grande = []
    for i in range(9):
        fila = []
        for j in range(9):
            if i != j and (i + j) % 3 != 0:
                fila.append(1)
            else:
                fila.append(0)
        grande.append(fila)
    print("Básica:")
    coloreado_backtracking(grande, False, False, True)
    print("Con cota:")
    coloreado_backtracking(grande, True, False, True)
    print("Con cota y voraz:")
    coloreado_backtracking(grande, True, True, True)


"""
Práctica 3.2.3: Coloreado de grafos (Vuelta atrás)

Codificación de la solución:
    Vector con el color (0, 1, 2...) de cada vértice, según el orden de la matriz de
    adyacencia. El valor es el nº de colores usados. Grafo vacío: (0, []).
    Siempre hay solución.

Decisión en cada nivel v:
    Color del vértice v, entre 0 y "usados" (usados = abrir un color nuevo). Limitar
    así los colores evita explorar coloreados idénticos con los colores permutados.

Podas:
    - Factibilidad: un vértice no puede tomar el color de un vecino ya coloreado.
    - Cota: si la cota optimista no mejora la mejor solución conocida, se corta la rama.

Cota optimista:
    El mayor entre los colores ya usados y el tamaño de una clique del grafo. Los
    vértices de una clique son vecinos entre sí, así que necesitan colores distintos
    y el óptimo nunca puede ser menor.

Cota pesimista (estrategia voraz):
    Recorrer los vértices en orden y dar a cada uno el primer color que no usen sus
    vecinos ya coloreados.
"""