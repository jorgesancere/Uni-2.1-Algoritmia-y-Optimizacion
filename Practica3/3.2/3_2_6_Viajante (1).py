
import numpy as np


def calcular_cota_optimista(D, actual, visitado, coste):
    """Coste actual + salida más barata de la ciudad actual y de cada pendiente."""
    n = len(D)

    pendientes = []
    for u in range(n):
        if not visitado[u]:
            pendientes.append(u)

    # ciudades desde las que hay que salir y ciudades a las que se puede llegar
    origenes = [actual] + pendientes
    destinos = pendientes + [0]

    total = 0
    for u in origenes:
        minimo = np.inf
        for v in destinos:
            if v != u and D[u][v] != -1 and D[u][v] < minimo:
                minimo = D[u][v]
        if minimo == np.inf:
            return np.inf                      # esta ciudad no tiene salida posible
        total = total + minimo

    return coste + total


def calcular_cota_pesimista(D):
    """Voraz. Devuelve (coste, ruta) o (-1, None)."""
    n = len(D)
    visitado = [False] * n
    visitado[0] = True
    ruta = [0]
    actual = 0
    total = 0

    for paso in range(n - 1):
        mejor = -1
        for j in range(n):
            if not visitado[j] and D[actual][j] != -1:
                if mejor == -1 or D[actual][j] < D[actual][mejor]:
                    mejor = j
        if mejor == -1:
            return -1, None                    # atascado
        total = total + D[actual][mejor]
        visitado[mejor] = True
        ruta.append(mejor)
        actual = mejor

    if D[actual][0] == -1:
        return -1, None                        # no hay arista de vuelta
    ruta.append(0)
    return total + D[actual][0], ruta


def backtracking(D, actual, coste, visitado, ruta, best, usar_cota=True):
    best["iters"] += 1
    n = len(D)

    # Caso base: todas las ciudades visitadas, hay que volver a la 0
    if len(ruta) == n:
        if D[actual][0] != -1:
            total = coste + D[actual][0]
            if total < best["cost"]:
                best["cost"] = total
                best["solution"] = ruta.copy()
                best["solution"].append(0)
        return

    # Poda por cota optimista
    if usar_cota:
        cota = calcular_cota_optimista(D, actual, visitado, coste)
        if cota >= best["cost"]:
            return

    for j in range(n):
        if not visitado[j] and D[actual][j] != -1:
            visitado[j] = True
            ruta.append(j)
            backtracking(D, j, coste + D[actual][j], visitado, ruta, best, usar_cota)
            ruta.pop()                         # deshacer
            visitado[j] = False


def viajante_backtracking(D, usar_cota=True, usar_voraz=True, mostrar_llamadas=False):
    """Devuelve (coste, ruta) o (-1, None)."""
    n = len(D)
    if n == 1:
        return 0, [0, 0]

    best = {"solution": None, "cost": np.inf, "iters": 0}

    if usar_voraz:
        coste, ruta = calcular_cota_pesimista(D)
        if coste != -1:
            best["cost"] = coste
            best["solution"] = ruta

    visitado = [False] * n
    visitado[0] = True
    backtracking(D, 0, 0, visitado, [0], best, usar_cota)

    if mostrar_llamadas:
        print("Llamadas recursivas:", best["iters"])

    if best["solution"] is None:
        return -1, None
    return best["cost"], best["solution"]


if __name__ == '__main__':
    D = [[0, 2, 9, 10],
         [2, 0, 6, -1],
         [9, 6, 0, 3],
         [10, -1, 3, 0]]
    print(viajante_backtracking(D))                                   # (21, [0, 1, 2, 3, 0])
    print(viajante_backtracking([[0, 1, -1], [1, 0, 1], [-1, 1, 0]])) # (-1, None)
    D2 = [[0, 7, 6, 8], [7, 0, 1, 8], [6, 1, 0, 1], [8, 8, 1, 0]]
    print(viajante_backtracking(D2))                                  # (17, ...) el voraz daba 23

    import random
    random.seed(3)
    D9 = []
    for i in range(9):
        D9.append([0] * 9)
    for i in range(9):
        for j in range(i):
            D9[i][j] = random.randint(1, 30)
            D9[j][i] = D9[i][j]
    print("Básica:")
    viajante_backtracking(D9, False, False, True)
    print("Con cota:")
    viajante_backtracking(D9, True, False, True)
    print("Con cota y voraz:")
    viajante_backtracking(D9, True, True, True)







"""
Práctica 3.2.6: Viajante de comercio (Vuelta atrás)

Codificación de la solución:
    Lista de vértices visitados, empezando y acabando en el 0.
    El valor es el coste total. D[i][j] == -1 significa que no hay arista.
    Si no hay ruta: (-1, None).

Decisión en cada paso:
    A qué ciudad no visitada (con arista desde la actual) se va.

Podas:
    - Factibilidad: una ciudad pendiente sin salida posible, o sin arista de vuelta
      al 0, hace que la cota optimista valga infinito y la rama se corte.
    - Cota: coste actual + cota optimista >= mejor coste conocido.

Cota optimista:
    Del tramo que falta salen exactamente una arista de la ciudad actual y una de
    cada ciudad pendiente, y todas llegan a una pendiente o a la ciudad 0. Sumando
    la salida más barata posible de cada una se obtiene una cota inferior.

Cota pesimista (estrategia voraz):
    Vecino más cercano: desde la ciudad actual, ir a la no visitada más cercana, y
    al final volver a la 0. Si se atasca o no hay arista de vuelta, (-1, None).
"""