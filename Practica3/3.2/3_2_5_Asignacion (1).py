
import numpy as np


def calcular_cota_optimista(B, W, ocupada, i, coste):
    """Coste actual + mínimo estimado de los trabajadores i..n-1."""
    n = len(B)

    # Cota por trabajadores
    por_trabajadores = 0
    for k in range(i, n):
        minimo = np.inf
        for j in range(n):
            if not ocupada[j]:
                if W is None or W[k][j] == 1:
                    if B[k][j] < minimo:
                        minimo = B[k][j]
        if minimo == np.inf:
            return np.inf                      # este trabajador no tiene tarea posible
        por_trabajadores = por_trabajadores + minimo

    # Cota por tareas
    por_tareas = 0
    for j in range(n):
        if not ocupada[j]:
            minimo = np.inf
            for k in range(i, n):
                if W is None or W[k][j] == 1:
                    if B[k][j] < minimo:
                        minimo = B[k][j]
            if minimo == np.inf:
                return np.inf                  # nadie puede hacer esta tarea
            por_tareas = por_tareas + minimo

    if por_trabajadores > por_tareas:
        return coste + por_trabajadores
    return coste + por_tareas


def calcular_cota_pesimista(B, W=None):
    """Voraz. Devuelve (coste, vector a) o (-1, None) si algún trabajador se queda sin tarea."""
    n = len(B)
    ocupada = [False] * n
    a = []
    total = 0

    for i in range(n):
        mejor = -1
        for j in range(n):
            if not ocupada[j]:
                if W is None or W[i][j] == 1:
                    if mejor == -1 or B[i][j] < B[i][mejor]:
                        mejor = j
        if mejor == -1:
            return -1, None
        ocupada[mejor] = True
        a.append(mejor)
        total = total + B[i][mejor]

    return total, a


def backtracking(B, W, i, coste, ocupada, sol, best, usar_cota=True):
    best["iters"] += 1
    n = len(B)

    # Caso base: todos los trabajadores tienen tarea
    if i == n:
        if coste < best["cost"]:
            best["cost"] = coste
            best["solution"] = sol.copy()
        return

    # Poda por cota optimista (incluye la factibilidad: infinito si no hay salida)
    if usar_cota:
        cota = calcular_cota_optimista(B, W, ocupada, i, coste)
        if cota >= best["cost"]:
            return

    for j in range(n):
        if ocupada[j]:
            continue
        if W is not None and W[i][j] != 1:
            continue
        ocupada[j] = True
        sol.append(j)
        backtracking(B, W, i + 1, coste + B[i][j], ocupada, sol, best, usar_cota)
        sol.pop()                              # deshacer
        ocupada[j] = False


def asignacion_backtracking(B, W=None, usar_cota=True, usar_voraz=True, mostrar_llamadas=False):
    """Devuelve (coste total, vector a) o (-1, None)."""
    n = len(B)
    if n == 0:
        return 0, []

    best = {"solution": None, "cost": np.inf, "iters": 0}

    if usar_voraz:
        coste, a = calcular_cota_pesimista(B, W)
        if coste != -1:
            best["cost"] = coste
            best["solution"] = a

    backtracking(B, W, 0, 0, [False] * n, [], best, usar_cota)

    if mostrar_llamadas:
        print("Llamadas recursivas:", best["iters"])

    if best["solution"] is None:
        return -1, None
    return best["cost"], best["solution"]


if __name__ == '__main__':
    B = [[9, 2, 7],
         [6, 4, 3],
         [5, 8, 1]]
    print(asignacion_backtracking(B))                                      # (9, [1, 0, 2])
    print(asignacion_backtracking(B, [[1, 0, 1], [1, 1, 0], [0, 1, 1]]))   # (14, [0, 1, 2])
    print(asignacion_backtracking(B, [[1, 0, 0], [1, 0, 0], [0, 1, 1]]))   # (-1, None)
    print(asignacion_backtracking([[1, 2], [1, 100]]))                     # (3, [1, 0])

    import random
    random.seed(3)
    B9 = []
    for i in range(9):
        fila = []
        for j in range(9):
            fila.append(random.randint(1, 50))
        B9.append(fila)
    print("Básica:")
    asignacion_backtracking(B9, None, False, False, True)
    print("Con cota:")
    asignacion_backtracking(B9, None, True, False, True)
    print("Con cota y voraz:")
    asignacion_backtracking(B9, None, True, True, True)









"""
Práctica 3.2.5: Asignación de tareas (Vuelta atrás)

Codificación de la solución:
    Vector a donde a[i] es la tarea (desde 0) asignada al trabajador i.
    El valor es el coste total. W (opcional): W[i][j] == 1 si el trabajador i puede
    hacer la tarea j. Si no hay solución: (-1, None).

Decisión en cada nivel i:
    Qué tarea libre (y permitida) hace el trabajador i.

Podas:
    - Factibilidad: si un trabajador pendiente o una tarea libre se queda sin ninguna
      opción, la cota optimista vale infinito y la rama se corta.
    - Cota: coste actual + cota optimista >= mejor coste conocido.

Cota optimista (se toma la mayor de dos cotas válidas):
    - Por trabajadores: cada trabajador pendiente pagará como poco su tarea libre
      más barata.
    - Por tareas: cada tarea libre la hará algún trabajador pendiente, como poco
      al mínimo coste.
    Las dos permiten repetir elecciones, así que nunca superan el óptimo.

Cota pesimista (estrategia voraz):
    A cada trabajador, en orden, su tarea libre (y permitida) más barata.
"""